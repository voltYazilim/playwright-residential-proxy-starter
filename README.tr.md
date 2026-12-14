# Playwright, Puppeteer & Scrapy Residential Proxy Başlangıç Şablonları

[English Documentation (README.md)](./README.md)

**Dönen (rotating)** ve **sabit (sticky)** residential proxy'lerle uyumlu, doğrudan üretime hazır web scraping ve tarayıcı otomasyon şablonları:

- Her worker/oturum için benzersiz sticky IP oturumu
- Ülke, saat dilimi (`timezoneId`) ve tarayıcı dili (`locale`) eşleştirme
- **Trafik Tasarrufu:** Görsel, font ve medya engelleme ile residential GB kullanımında **%60–80 tasarruf**
- **Scrapy Downloader Middleware** (her istekte yeni residential IP)

## Dahil Edilen Dosyalar

- `playwright_sticky.mjs` — Node.js Playwright (Sticky + Trafik Tasarrufu)
- `playwright_async.py` — Python Async Playwright
- `scrapy_middleware.py` — Python Scrapy Dönen Residential Middleware

## Entegrasyon Rehberleri & Ücretsiz Araçlar

- [Playwright Proxy Kurulum Rehberi](https://hasproxy.com/tr/integrations/playwright)
- [Puppeteer Proxy Rehberi](https://hasproxy.com/tr/integrations/puppeteer)
- [Scrapy Proxy Rehberi](https://hasproxy.com/tr/integrations/scrapy)
- [Ücretsiz Online Proxy Kontrol](https://hasproxy.com/tr/tools/proxy-checker) · [Rotasyon Testi](https://hasproxy.com/tr/tools/rotation-test)

**[HasProxy](https://hasproxy.com/tr)** — 195+ ülkede süresi dolmayan residential proxy (**$1/GB**'dan başlayan fiyatlarla, HTTP/SOCKS5, Kart & Kripto).
