from config.config import PROJECTCONFIG
from logger.logger import logger
import sys
from logger.scrapper_exception import ScraperException
from config.config import BORWSERCONFIG,SEARCHCONFIG,SPECIALEXTRACTIONCONFIG,CSVFILEWRITERCONFIG
from config.artifact import special_scroll_artifact,csv_writer_artifact
from components.browser import BROWSER
from components.search import SEARCH
from components.special_extraction import SPECIAL_EXTRACTION
from components.csvfilewriter import CSVFILEWRITER
from utils.common import scroll_once,write_scroll_log
import asyncio



class SpecialGoogleMapsScraper:

    def __init__(self, query):

        self.query = query

        self.project_config = PROJECTCONFIG(
            query=self.query
        )

        self.logger = logger(
            project_config=self.project_config,
            query=self.query
        )

        self.browserconfig = BORWSERCONFIG(
            projectconfig=self.project_config
        )

        self.searchconfig = SEARCHCONFIG(
            browserconfig=self.browserconfig
        )

        self.extractionconfig = SPECIALEXTRACTIONCONFIG(
            projectconfig=self.project_config
        )

        self.csvwriterconfig = CSVFILEWRITERCONFIG(
            projectconfig=self.project_config,
            query=self.query
        )


    async def scrape(self):

        # BROWSER
        browser = BROWSER(
            browserconfig=self.browserconfig,
            logger=self.logger
        )

        page = await browser.get_browser()


        # SEARCH
        search = SEARCH(
            page=page,
            searchconfig=self.searchconfig,
            logger=self.logger
        )

        page = await search.perform_search()


        # SPECIAL EXTRACTION
        extraction = SPECIAL_EXTRACTION(
            specialextractionconfig=self.extractionconfig,
            special_scroll_artifact=special_scroll_artifact,
            logger=self.logger,
            page=page
        )

        dictionary, scroll_file_path = (
            await extraction.start_special_extraction()
        )


        # CSV WRITER
        csvfilewriter = CSVFILEWRITER(
            csvfilewriterconfig=self.csvwriterconfig,
            logger=self.logger
        )

        csv_artifact = csvfilewriter.csv_file_writer(
            dictionary
        )


        self.logger.logger.info(
            f"ENDED THE COMPLETE TASK "
            f"CSV CREATED PATH : {csv_artifact}"
        )

        return csv_artifact