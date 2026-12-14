"""
Drop-in Scrapy Downloader Middleware for per-request rotating residential proxies.
Add to settings.py:
    DOWNLOADER_MIDDLEWARES = {"scrapy_middleware.ResidentialProxyMiddleware": 350}
    PROXY_HOST = "rs.hasproxy.com"
    PROXY_PORT = 8082
    PROXY_USER = "your_username"
    PROXY_PASS = "your_password"
    PROXY_COUNTRY = "us"
"""
import base64


class ResidentialProxyMiddleware:
    def __init__(self, host, port, user, password, country):
        self.proxy_url = f"http://{host}:{port}"
        username = f"{user}+country={country}+mode=fast"
        token = base64.b64encode(f"{username}:{password}".encode()).decode()
        self.auth_header = f"Basic {token}"

    @classmethod
    def from_crawler(cls, crawler):
        s = crawler.settings
        return cls(
            host=s.get("PROXY_HOST", "rs.hasproxy.com"),
            port=s.getint("PROXY_PORT", 8082),
            user=s.get("PROXY_USER", ""),
            password=s.get("PROXY_PASS", ""),
            country=s.get("PROXY_COUNTRY", "us"),
        )

    def process_request(self, request, spider):
        request.meta["proxy"] = self.proxy_url
        request.headers["Proxy-Authorization"] = self.auth_header
