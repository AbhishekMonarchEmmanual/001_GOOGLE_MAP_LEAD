import os , sys
from playwright.async_api import async_playwright
from config.config import (PROJECTCONFIG,
                           EXTRATIONCONFIG)
from logger.logger import logger
from logger.scrapper_exception import ScraperException
from utils.common import (scroll_once,
                          write_scroll_log, 
                          create_dir,
                          create_empty_buisness_dictionary)
from config.artifact import scroll_artifact
import asyncio
from config.setting import *
from pathlib import Path



class EXTRACTION:
    def __init__(self,extractionconfig:EXTRATIONCONFIG,scroll_artifact:scroll_artifact,logger:logger,page) -> dict:
        self.projectconfig = extractionconfig.projectconfig
        self.extractionconfig = extractionconfig
        self.logger = logger
        self.page = page
        self.scroll_folder_path = extractionconfig.scroll_folder_path
        self.scroll_file_name = extractionconfig.scroll_file_name
        self.scroll_artifact = scroll_artifact
    async def start_extraction(self):

        self.logger.logger.info(f'Starting The Extraction Phase 1')
        self.logger.logger.info(f"create buisness empty list and processed cards")
        business = []
        processed = 0
        self.logger.logger.info(f'Start The Card And Feed Creation')
        cards = self.page.locator(RESULT_CARD_SELECTOR)
        await cards.first.wait_for(state=RESULT_CARD_STATE)
        feeds = self.page.locator(RESULT_FEED_SELECTOR)
        self.logger.logger.info(f'cards :{await cards.count()}')
        self.logger.logger.info(f'feeds : {await feeds.count()}')
        self.logger.logger.info(f"Entering Extraction Loop")
        while True:
            current_cards = await cards.count()           
            for i in range(processed,current_cards):
                card = cards.nth(i)
                
                businesses = create_empty_buisness_dictionary()
                
                self.logger.logger.info(f"Dictionary created empty : {businesses}")
            #NAME
            
                try:
                    self.logger.logger.info(f"NAME EXTRACTION STARTED")
                    name_locator = card.locator(NAME_CARD_LOCATOR)
                    if await name_locator.count() > 0:
                        name = await name_locator.first.text_content()
                        businesses['Name'] = name.strip() if name else 'NA'
                    else :
                        businesses['Name'] = 'NA'
                    self.logger.logger.info(f"NAME EXTRACTED : {businesses['Name']}")
                    
                except Exception as e:
                    self.logger.logger.error(ScraperException(error=e,error_details=sys))
                    businesses['Name'] = 'NA'
                #RATINGS
                try:
                    self.logger.logger.info(f"RATING RXTRACTION BEGINES")
                    rating_locator = card.locator(RATING_CARD_LOCATOR)
                    if await rating_locator.count() > 0:
                        rating = await rating_locator.first.text_content()
                        businesses['Rating'] = float(rating.strip()) if rating else 'NA'
                    else:
                        businesses['Rating'] = 'NA'
                    self.logger.logger.info(f"business name : {businesses['Name']} and buisness rating : {businesses['Rating']} ")
                except Exception as e :
                    self.logger.logger.error(ScraperException(error= e, error_details=sys))
                    businesses['Rating'] = 'NA'
                #Reviews
                try:
                    reviews_locator = card.locator(REVIEWS_CARD_LOCATOR)
                    if await reviews_locator.count() > 0 :
                        reviews = await reviews_locator.first.text_content()
                        businesses['Reviews'] = int(
                        reviews.replace("(", "")
                            .replace(")", "")
                            .replace(",", "")
                            .strip()
                    ) if reviews else 'NA'

                    else:

                        businesses['Reviews'] = 'NA'
                    self.logger.logger.info(f"Reviews    -> {businesses['Name']} | {businesses['Reviews']}")
                except Exception as e :
                    self.logger.logger.error(ScraperException(error=e,error_details=sys))
                    businesses['Reviews'] = 'NA' 
                
                # ---------------- Details ----------------
        
                try:

                    details = await card.evaluate("""
                    (card) => {
                        return [...card.querySelectorAll(".W4Efsd")]
                            .map(x => x.innerText);
                    }
                    """)

                    # ---------------- Category + Address ----------------

                    if len(details) >= 3:

                        top = [
                            x.strip()
                            for x in details[2].split("·")
                            if x.strip()
                        ]

                        if len(top) > 0:
                            businesses['Category'] = top[0]
                        else:
                            businesses['Category'] = 'NA'

                        if len(top) > 1:
                            businesses['Address'] = top[-1]
                        else:
                            businesses['Address'] = 'NA'

                    else:

                        businesses['Category'] = 'NA'
                        businesses['Address'] = 'NA'
                        
                # ---------------- Status ----------------

                    if len(details) >= 4:

                        bottom = [
                            x.strip()
                            for x in details[3].split("·")
                            if x.strip()
                        ]

                        if len(bottom) > 0:
                            businesses['Status'] = bottom[0]
                        else:
                            businesses['Status'] = 'NA'

                    else:

                        businesses['Status'] = 'NA'
                        self.logger.logger.info(f"Details done ->  {businesses['Name']} | {businesses['Category']}  {businesses['Address']} {businesses['Status']}"
                    )

                except Exception as e:
                    self.logger.logger.error(ScraperException(error=e, error_details= sys))
                    businesses['Address'] = 'NA'
                    businesses['Category'] = 'NA'
                    businesses['Status'] = 'NA'
                # ATTRIBUTES
                self.logger.logger.info(f'Attributes')
                try:

                    attrs = await card.evaluate("""
                    (card) => {

                        return [...card.querySelectorAll(".google-symbols")]
                            .map(x => x.getAttribute("aria-label"))
                            .filter(x => x);

                    }
                    """)
                    
                    attrs = [x for x in attrs if 'stars' not in x.lower()]
                    if attrs :
                        businesses['Attributes'] = "|".join(attrs)
                        
                    else:
                        businesses['Attributes'] = 'NA'
                    self.logger.logger.info(f"Attributes done -> {businesses['Name']}| {businesses['Attributes']}")
                except Exception as e:
                    self.logger.logger.error(ScraperException(error=e, error_details=sys))
                    businesses['Attributes'] = 'NA'

                #PHONE
                self.logger.logger.info(f"PHONE NUMBER EXTRACTION")
                try:
                    phone_locator = card.locator(PHONE_LOCATOR)
                    if await phone_locator.count() > 0:
                        phone = await phone_locator.first.text_content()
                        businesses['Phone'] = phone.strip() if phone else 'NA'
                    else :
                        businesses['Phone'] = 'NA'
                    self.logger.logger.info(f"Phone number extracted {businesses['Name']} | {businesses['Phone']}")
                except Exception as e:
                    self.logger.logger.error(ScraperException(e,sys))
                    businesses['Phone'] = 'NA'
                
                # Website 
                self.logger.logger.info(f"WEBSITE EXTRACTION")
                try:
                    website_locator = card.locator(WEBSITE_LOCATOR)
                    if await website_locator.count() > 0:
                        href = await website_locator.first.get_attribute('href')
                        businesses['Website'] = href if href else 'NA'
                    else :
                        businesses['Website'] = 'NA'
                    self.logger.logger.info(f"{businesses['Name']} | {businesses['Website']}")
                except Exception as e:
                    self.logger.logger.error(ScraperException(e,sys))
                    businesses['Website'] = 'NA'
                self.logger.logger.info("VISIT SITE EXTRACTION")

                try:
                    visit_site_locator = card.locator(VISIT_SITE_LOCATOR)

                    if await visit_site_locator.count() > 0:

                        aria_label = await visit_site_locator.first.get_attribute("aria-label")

                        if aria_label and "Visit site ·" in aria_label:
                            businesses["Visit Site"] = aria_label.split("Visit site ·", 1)[1].strip()
                        else:
                            businesses["Visit Site"] = "NA"

                    else:
                        businesses["Visit Site"] = "NA"

                    self.logger.logger.info(
                        f"{businesses['Name']} | {businesses['Visit Site']}"
                    )

                except Exception as e:
                    self.logger.logger.error(ScraperException(e, sys))
                    businesses['Visit Site'] = 'NA'
                
                self.logger.logger.info("BOOK ONLINE EXTRACTION")

                try:
                    book_online_locator = card.locator(BOOK_ONLINE_LOCATOR)

                    if await book_online_locator.count() > 0:
                        href = await book_online_locator.first.get_attribute("href")
                        businesses["Book Online"] = href if href else "NA"
                    else:
                        businesses["Book Online"] = "NA"

                    self.logger.logger.info(
                        f"{businesses['Name']} | {businesses['Book Online']}"
                    )

                except Exception as e:
                    self.logger.logger.error(ScraperException(e, sys))
                    businesses['Book Online'] = 'NA'

                business.append(businesses)
                self.logger.logger.info(f"DICTIONARY APPENDED")
                self.logger.logger.info(f'CHECK processed : {processed}, current_cards{current_cards}')
                processed = current_cards
                self.logger.logger.info(f'making current cards and processed equal CHECK processed : {processed}, current_cards{current_cards}')
            #BREAK SCRIPT
            end = self.page.locator(
                "text=You've reached the end of the list."
            )

            try:
                if await end.count() > 0:
                    self.logger.logger.info("Reached end of list")
                    break

            except Exception as e:
                self.logger.logger.warning(
                    f"Unable to check end of list: {e}"
                )
                break
            #SCROLL
            self.logger.logger.info(f"SCROLL {i}")
            try:
                before, after = await scroll_once(
                    page=self.page,
                    card=cards,
                    feed=feeds
                )

            except Exception as e:
                self.logger.logger.warning(
                    f"Scrolling interrupted. Stopping extraction gracefully. :{e}"
                )
                break
            create_dir(self.scroll_folder_path)
            await write_scroll_log(before = before, after = after, path= self.scroll_file_name)
        self.logger.logger.info(f"RETURNING THE BUISNESS")
        scroll_artifact_file_path = scroll_artifact(scroll_filepath= self.scroll_file_name)
        return business, scroll_artifact_file_path.scroll_filepath
                

                    
                
            
                
                
        
        
        