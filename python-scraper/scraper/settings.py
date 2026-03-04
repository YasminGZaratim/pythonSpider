BOT_NAME = "scraper"

SPIDER_MODULES = ["scraper.spiders"]
NEWSPIDER_MODULE = "scraper.spiders"

ROBOTSTXT_OBEY = True
DOWNLOAD_DELAY = 1
RANDOMIZE_DOWNLOAD_DELAY = True
CONCURRENT_REQUESTS = 8
CONCURRENT_REQUESTS_PER_DOMAIN = 4
DEPTH_LIMIT = 2

USER_AGENT = "Mozilla/5.0 (compatible; ScraperBot/1.0)"

LOG_LEVEL = "INFO"

CLOSESPIDER_ITEMCOUNT = 20

FEEDS = {
    "C:/Users/HP/Desktop/API/api-calculo-tributario/python-scraper/resultados/%(name)s_%(time)s.json": {
        "format": "json",
        "encoding": "utf8",
        "overwrite": True,
    }
}