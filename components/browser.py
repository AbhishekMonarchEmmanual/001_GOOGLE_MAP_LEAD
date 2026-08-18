import sys
from playwright.async_api import async_playwright
from config.config import BORWSERCONFIG

from logger.logger import logger
from logger.scrapper_exception import ScraperException


class BROWSER:
    def __init__(self, 
                 browserconfig:BORWSERCONFIG,
                 logger:logger):
        
        self.browserconfig = browserconfig
        self.logger = logger
        
    async def get_browser(self):
        try:
            self.logger.logger.info(f"INITIATING BROWSER WITH HEADLESS MODE: {self.browserconfig.HEADLESS}")
            self.playwright = await async_playwright().start()
            self.logger.logger.info(f"LAUNCHING BROWSER WITH HEADLESS MODE: {self.browserconfig.HEADLESS}")
            self.browser = await self.playwright.chromium.launch(headless=self.browserconfig.HEADLESS)
            self.context = await self.browser.new_context()
            self.logger.logger.info(f"CREATING NEW PAGE IN BROWSER")
            self.page = await self.context.new_page()
            self.page.set_default_timeout(self.browserconfig.DEFAULT_TIMEOUT)
            self.logger.logger.info(f"Opening URL: {self.browserconfig.GOOGLE_MAPS_URL}")
            await self.page.goto(self.browserconfig.GOOGLE_MAPS_URL, wait_until=self.browserconfig.WAIT_UNTIL)
            self.logger.logger.info(
    "Waiting for Google Maps to initialize..."
)

            await self.page.wait_for_function(
                self.browserconfig.MAPS_READY_JS
            )

            self.logger.logger.info(
                "Google Maps loaded successfully."
            )
            self.logger.logger.info(f"PAGE OPENED SUCCESSFULLY: {self.browserconfig.GOOGLE_MAPS_URL}")
            
            return self.page
    
        
        except Exception as e:
            self.logger.logger.exception(ScraperException(error=e, error_details=sys))
            raise ScraperException(error=e, error_details=sys)
