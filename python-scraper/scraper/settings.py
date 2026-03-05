BOT_NAME = "scraper"

SPIDER_MODULES = ["scraper.spiders"]
NEWSPIDER_MODULE = "scraper.spiders"

# Desativado para não ser bloqueado pelo robots.txt do site
ROBOTSTXT_OBEY = False

DOWNLOAD_DELAY = 1
RANDOMIZE_DOWNLOAD_DELAY = True
CONCURRENT_REQUESTS = 4
CONCURRENT_REQUESTS_PER_DOMAIN = 2
DEPTH_LIMIT = 2

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

LOG_LEVEL = "WARNING"

FEEDS = {
    "C:/Users/HP/Desktop/API/api-calculo-tributario/python-scraper/resultados/%(name)s_%(time)s.json": {
        "format": "json",
        "encoding": "utf8",
        "overwrite": True,
    }
}