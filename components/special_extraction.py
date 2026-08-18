import os , sys
from playwright.async_api import async_playwright
from config.config import (PROJECTCONFIG,
                           EXTRATIONCONFIG,SPECIALEXTRACTIONCONFIG)
from logger.logger import logger
from logger.scrapper_exception import ScraperException
from utils.common import (scroll_once,
                          write_scroll_log, 
                          create_dir,
                          create_empty_buisness_dictionary)
from config.artifact import special_scroll_artifact
import asyncio
from config.setting import *
from pathlib import Path

class SPECIAL_EXTRACTION:
    def __init__(self,specialextractionconfig:SPECIALEXTRACTIONCONFIG,special_scroll_artifact:special_scroll_artifact,logger:logger,page) -> dict:
        self.specialextractionconfig = specialextractionconfig
        self.projectconfig = specialextractionconfig.projectconfig
        self.logger = logger
        self.page = page
        self.special_scroll_folder_path = self.specialextractionconfig.scroll_folder_path
        self.scroll_file_name = self.specialextractionconfig.scroll_file_name
        self.special_scroll_artifact = special_scroll_artifact
    async def start_special_extraction(self):
        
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
        self.logger.logger.info(f"Entering While Extraction Loop")
        while True:
            current_cards = await cards.count() 
            self.logger.logger.info("entering for loop")          
            for i in range(processed,current_cards):
                self.logger.logger.info(f'========================{i}=================================')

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
                        businesses['Status'] = " | ".join(x.strip() for x in details[3:] if x.strip())
                        
                        

                    else:
                        businesses['Status'] = 'NA'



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
                        if href :
                            href = href.split("?")[0]
                        businesses["Book Online"] = href if href else "NA"
                    else:
                        businesses["Book Online"] = "NA"

                    self.logger.logger.info(
                        f"{businesses['Name']} | {businesses['Book Online']}"
                    )

                except Exception as e:
                    self.logger.logger.error(ScraperException(e, sys))
                    businesses['Book Online'] = 'NA'
                #FEATURES
                self.logger.logger.info("Features")

                try:

                    features = await card.evaluate("""
                    (card) => {

                        return [...card.querySelectorAll(".qty3Ue")]
                            .map(x => x.innerText.trim())
                            .filter(x => x);

                    }
                    """)

                    if features:
                        businesses["Features"] = " | ".join(features)

                    else:
                        businesses["Features"] = "NA"

                    self.logger.logger.info(
                        f"Features done -> {businesses['Name']} | {businesses['Features']}"
                    )

                except Exception as e:

                    self.logger.logger.error(
                        ScraperException(error=e, error_details=sys)
                    )

                    businesses["Features"] = "NA"
                    
                self.logger.logger.info("Action URLs")
                #ACTIONS
                try:

                    actions = await card.evaluate("""
                    (card) => {

                        return [...card.querySelectorAll(".qty3Ue a")]
                            .map(x => x.href)
                            .filter(x => x);

                    }
                    """)
                    
                    actions = [url.split("?")[0] for url in actions]
                    if len(actions) >= 1:
                        businesses["Action URL 1"] = actions[0]
                    else:
                        businesses["Action URL 1"] = "NA"

                    if len(actions) >= 2:
                        businesses["Action URL 2"] = actions[1]
                    else:
                        businesses["Action URL 2"] = "NA"

                    self.logger.logger.info(
                        f"Action URLs done -> {businesses['Name']} | "
                        f"{businesses['Action URL 1']} | "
                        f"{businesses['Action URL 2']}"
                    )

                except Exception as e:

                    self.logger.logger.error(
                        ScraperException(error=e, error_details=sys)
                    )

                    businesses["Action URL 1"] = "NA"
                    businesses["Action URL 2"] = "NA"
                    
                self.logger.logger.info("STARTING THE CLICK SPECIAL EXTRACTION")

                #CLICK
                try:
                    await card.click()
                    self.logger.logger.info(f"CLICKED -> {businesses['Name']}")
                    await self.page.wait_for_timeout(CARD_CLICK_TIMEOUT)
                    self.logger.logger.info(f"5 sec wait -> {businesses['Name']}")
                    panel = self.page.locator(f'div[role="main"][aria-label="{businesses["Name"]}"]')
                    if await panel.count() > 0 :
                        self.logger.logger.info(f"PANEL COUNT: {await panel.count()}")
                        result = await panel.evaluate(
                            f"""
                            el => {{
                                const elements = [el, ...el.querySelectorAll('*')];

                                const scrollable = elements.find(
                                    e => e.scrollHeight > e.clientHeight
                                        && getComputedStyle(e).overflowY !== 'visible'
                                );

                                if (!scrollable) return {{found: false}};

                                scrollable.scrollTop += {Y};

                                return {{
                                    found: true,
                                    scrollTop: scrollable.scrollTop,
                                    scrollHeight: scrollable.scrollHeight,
                                    clientHeight: scrollable.clientHeight
                                }};
                            }}
                            """
                        )
                        self.logger.logger.info(f"SCROLL RESULT: {result}")
                        await self.page.wait_for_timeout(DETAIL_PANEL_TIMEOUT)
                        self.logger.logger.info(f"DETAIL PANEL SCROLL INTIATED")
                    else:
                        self.logger.logger.info(f"CANT SCROLL")
                        pass
                    self.logger.logger.info(f"OPEN: card opened -> {businesses['Name']}")
                except Exception as e:
                    self.logger.logger.info(f"NO CLICK HAPPEN {ScraperException(e,sys)}")
                    businesses['Website'] = 'NA'
                    businesses['Phone'] = 'NA'
                    pass
                #WEBSITE
                try:
                    self.logger.logger.info(f"trying website extraction")
                    website = await self.page.evaluate("""
                    () => {
                        const element = document.querySelector('[data-item-id="authority"]');

                        if (!element) {
                            return null;
                        }

                        return element.href;
                    }
                    """)
                    if website:
                        businesses['Website']= website
                        self.logger.logger.info(f"{businesses['Name']} : {businesses['Website']}")
                    else :
                        businesses['Website'] = 'NA'
                        
                except Exception as e :
                    self.logger.logger.error(f'{ScraperException(e,sys)}')
                    businesses['Website'] = 'NA'
                self.logger.logger.info(f"extraction done {businesses['Name']} -> {businesses['Website']}")      
                # phone Number
                self.logger.logger.info(f"Trying to extract phone number {businesses['Name']}")
                try:
                    phone = await self.page.evaluate("""
                    () => {
                        const element = document.querySelector('[data-item-id^="phone:"]');

                        if (!element) {
                            return null;
                        }

                        return element.innerText.trim();
                    }
                    """)
                    if phone:
                        businesses["Phone"]= phone
                        self.logger.logger.info(f"{businesses['Name']}: {businesses['Phone']}")
                    else:
                        businesses['Phone'] = "NA"
                except Exception as e:
                    self.logger.logger.error(f"{ScraperException(e,sys)}")
                    businesses["Phone"] = "NA"
                self.logger.logger.info(f"PHONR DONE {businesses['Name']}-> {businesses['Phone']}")
                
                
                
                
                
                try:
                    
                    close_button = self.page.locator(
                                    'button[aria-label="Close"][jscontroller="soHxf"]'
                                )
                    self.logger.logger.info(f"CLOSE BUTTON VISIBLE : {await close_button.count()}")
                    if await close_button.count()>0:
                        self.logger.logger.info(f"CLOSE BUTTON VISIBLE : {await close_button.first.is_visible()}")
                        await close_button.first.click()
                        self.logger.logger.info(f"CLOSE CLICKED")
                        await self.page.wait_for_function(
                                        """card => !card.classList.contains("CdoAJb")""",
                                        arg=await card.element_handle()
                                    )
                        self.logger.logger.info("CARD CLOSED WAIT CHECK ")
                    
                    else:
        
                        self.logger.logger.info("NO CLOSE BUTTON FOUND")
                        pass


                    
                                
                except Exception as e:
                    self.logger.logger.info("No close happen")
                    pass
                #DICTIONARY APPEND
                business.append(businesses)
                self.logger.logger.info(f"DICTIONARY APPENDED DONE")
                self.logger.logger.info(f'========================{i}___{businesses["Name"]}=================================')

            self.logger.logger.info(f"Exiting The For Loop")
            self.logger.logger.info(f'CHECK processed : {processed}, current_cards{current_cards}')
            processed = current_cards
            self.logger.logger.info(f'making current cards and processed equal CHECK processed : {processed}, current_cards{current_cards}')
            self.logger.logger.info(f"CHECKING FOR WHILE LOOP END CONDITION")
            end = self.page.locator(
                            "text=You've reached the end of the list."
                        )
            
            try:
                if await end.count() > 0:
                    self.logger.logger.info("Reached end of list")
                    break

            except Exception as e:
                self.logger.logger.warning(
                    f"Unable to check end of list: {ScraperException(e,sys)}"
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
                    f"Scrolling interrupted. :{e}"
                )
                break
            create_dir(self.special_scroll_folder_path)
            await write_scroll_log(before = before, after = after, path= self.scroll_file_name)
        self.logger.logger.info(f"RETURNING THE BUISNESS")
        scroll_artifact_file_path = self.special_scroll_artifact(scroll_filepath= self.scroll_file_name)
        return business, scroll_artifact_file_path.scroll_filepath
    
        
                    
                    