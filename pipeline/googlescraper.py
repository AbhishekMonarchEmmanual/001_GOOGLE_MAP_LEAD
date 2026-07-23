from config.config import PROJECTCONFIG
from logger.logger import logger
import sys
from logger.scrapper_exception import ScraperException
from config.config import BORWSERCONFIG,SEARCHCONFIG,EXTRATIONCONFIG,CSVFILEWRITERCONFIG
from config.artifact import scroll_artifact,csv_writer_artifact
from components.browser import BROWSER
from components.search import SEARCH
from components.extraction import EXTRACTION
from components.csvfilewriter import CSVFILEWRITER
from utils.common import scroll_once,write_scroll_log
import asyncio

query = "plumber New York USA"

class GoogleMapsScraper():
    def __init__(self,query):
        self.query = query
        self.project_config = PROJECTCONFIG(query=self.query)
        self.logger = logger(project_config = self.project_config,
                    query=self.query)
        self.browserconfig = BORWSERCONFIG(projectconfig=self.project_config)
        self.searchconfig = SEARCHCONFIG(browserconfig=self.browserconfig)
        self.extractionconfig = EXTRATIONCONFIG(projectconfig=self.project_config)
        self.csvwriterconfig = CSVFILEWRITERCONFIG(projectconfig=self.project_config,query=self.query)




    async def scrape(self):
        browser = BROWSER(browserconfig=self.browserconfig, logger=self.logger)

        page = await browser.get_browser()


        search = SEARCH(page=page,searchconfig=self.searchconfig,logger=self.logger)
        

        page = await search.perform_search()
        
        extraction = EXTRACTION(extractionconfig=self.extractionconfig,scroll_artifact= scroll_artifact,logger=self.logger, page=page)
        dictionary,scroll_file_path = await extraction.start_extraction()
        csvfilewriter = CSVFILEWRITER(csvfilewriterconfig=self.csvwriterconfig,logger=self.logger)
        csv_writer_artifact= csvfilewriter.csv_file_writer(dictionary)
        self.logger.logger.info("ENDED THE COMPLETE TASK CSV CREATED PATH : {csv_writer_artifact}")
        return csv_writer_artifact
