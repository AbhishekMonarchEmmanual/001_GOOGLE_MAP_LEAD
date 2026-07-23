import sys
from playwright.async_api import async_playwright
from config.config import BORWSERCONFIG
from config.config import SEARCHCONFIG
from logger.logger import logger
from logger.scrapper_exception import ScraperException

class SEARCH:
    def __init__(self,page,searchconfig:SEARCHCONFIG,logger:logger):
        self.page = page
        self.searchconfig = searchconfig
        self.logger = logger
        self.query = searchconfig.query
        
    async def perform_search(self):
        try:
            search_query = self.query
            self.logger.logger.info(f"Performing SEARCH COMPONENT")
            self.logger.logger.info(f"enter search box")
            self.logger.logger.info(f"page: {self.page}")
            self.logger.logger.info(f"type(page): {type(self.page)}")
            self.logger.logger.info(f"page.url: {self.page.url}")
            self.logger.logger.info(f"Performing search for query: {search_query}")
            search_box=  self.page.locator(self.searchconfig.SEARCH_BOX_SELECTOR)
            self.logger.logger.info("LOCATOR CREATED")
            await search_box.wait_for(state=self.searchconfig.SEARCH_BOX_STATE)
            self.logger.logger.info(f"Search box is visible ")
            self.logger.logger.info(f"Filling search box with query: {search_query}")

            
            await search_box.fill(search_query)
            await search_box.press('Enter')
            self.logger.logger.info(f"Clicking search button")
            #ENTERED THE QUERY AND CLICKED SEARCH BUTTON
            
            await self.page.wait_for_function(self.searchconfig.SEARCH_RESULTS_READY_JS)
            cards =  self.page.locator(self.searchconfig.RESULT_CARD_SELECTOR)
            await cards.first.wait_for(state=self.searchconfig.RESULT_CARD_STATE)
            feed = self.page.locator(self.searchconfig.RESULT_FEED_SELECTOR)
            

            self.logger.logger.info(f"cards count: {await cards.count()}")
            self.logger.logger.info(f"feed count: {await feed.count()}")
            self.logger.logger.info(f"Search completed for query: {search_query}")
            return self.page 
        except Exception as e:
            
            self.logger.logger.exception(ScraperException(error=e, error_details=sys))
            raise ScraperException(error=e, error_details=sys)