/**
 * Playwright per-context sticky residential proxy worker with bandwidth optimization.
 * Blocks images, fonts, and media to reduce residential GB consumption by 60-80%.
 */
import { chromium } from "playwright";

const HOST = process.env.PROXY_HOST || "rs.hasproxy.com";
const PORT = process.env.PROXY_HTTP_PORT || "8082";
const USER = process.env.PROXY_USER;
const PASS = process.env.PROXY_PASS;

if (!USER || !PASS) {
  console.error("Set PROXY_USER and PROXY_PASS environment variables.");
  process.exit(1);
}

async function runWorker(workerId, { country = "us", stickyMinutes = 30, saveBandwidth = true } = {}) {
  const browser = await chromium.launch({ headless: true });
  const sessionId = `pw${workerId}${Date.now().toString(36).slice(-4)}`;
  const username = stickyMinutes
    ? `${USER}+country=${country}+mode=normal+session=${sessionId}+time=${stickyMinutes}`
    : `${USER}+country=${country}+mode=fast`;

  const context = await browser.newContext({
    proxy: { server: `http://${HOST}:${PORT}`, username, password: PASS },
    locale: country === "de" ? "de-DE" : country === "tr" ? "tr-TR" : "en-US",
    timezoneId: country === "de" ? "Europe/Berlin" : country === "tr" ? "Europe/Istanbul" : "America/New_York",
  });

  const page = await context.newPage();

  if (saveBandwidth) {
    await page.route("**/*", (route) => {
      const type = route.request().resourceType();
      if (["image", "font", "media"].includes(type)) return route.abort();
      return route.continue();
    });
  }

  await page.goto("https://hasproxy.com/api/tools/my-ip", { waitUntil: "networkidle" });
  console.log(`[worker-${workerId}] Exit IP:`, await page.textContent("body"));

  await context.close();
  await browser.close();
}

await runWorker("01", { country: "us", stickyMinutes: 30 });
