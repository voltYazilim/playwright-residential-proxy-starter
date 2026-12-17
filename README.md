# Playwright, Puppeteer & Scrapy Residential Proxy Starter

[Türkçe Dokümantasyon (README.tr.md)](./README.tr.md) · [Русская документация (README.ru.md)](./README.ru.md)

Production-ready web scraping & browser automation templates configured for **rotating** and **sticky** residential proxies with:

- Per-context sticky sessions (keep one clean residential IP per worker/account)
- Country & timezone/locale alignment (prevents basic geo-mismatch flags)
- **Bandwidth Saver** route interceptor (blocks images, fonts & media to save **60–80% GB traffic**)
- Drop-in **Scrapy Downloader Middleware** for rotating residential scraping

## Files Included

| File | Stack | Mode |
|---|---|---|
| `playwright_sticky.mjs` | Node.js + Playwright | Sticky / Rotating + Bandwidth Blocker |
| `playwright_async.py` | Python Async Playwright | Sticky / Rotating + Bandwidth Blocker |
| `scrapy_middleware.py` | Python Scrapy | Rotating Residential Middleware |

## Setup

```bash
cp .env.example .env
# Fill PROXY_USER and PROXY_PASS

# Node.js
npm install playwright
node playwright_sticky.mjs

# Python
pip install playwright
python playwright_async.py
```

## Integration Guides & Free Diagnostic Tools

- [Playwright Residential Proxy Guide](https://hasproxy.com/en/integrations/playwright) · [Nodriver Stealth Guide](https://hasproxy.com/en/integrations/nodriver)
- [Puppeteer Proxy Setup](https://hasproxy.com/en/integrations/puppeteer) · [Scrapy Middleware](https://hasproxy.com/en/integrations/scrapy)
- **[socks5-udp-checker](https://github.com/voltYazilim/socks5-udp-checker)** · [Free Online Proxy Checker](https://hasproxy.com/en/tools/proxy-checker) · [Rotation Test](https://hasproxy.com/en/tools/rotation-test)

Powered by **[HasProxy](https://hasproxy.com)** — Never-expiring Residential Proxies across 195+ countries from **$1/GB** (HTTP/SOCKS5 UDP, no KYC, Card & Crypto with **+5% bonus**).
