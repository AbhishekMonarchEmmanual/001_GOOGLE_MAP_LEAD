from pathlib import Path
from datetime import datetime
from config.setting import *



class PROJECTCONFIG:
    
    def __init__(self,query):
        
        #______________________________
        # PROJECT ROOT_________________
        #______________________________
        
        self.ROOT_DIR = Path.cwd()
        self.query = query
        self.RUN_TIMESTAMP = datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
        #______________________________
        #Parent folder to our project Artifacts
        #______________________________
        self.ARTIFACT_DIR = Path.joinpath(self.ROOT_DIR,ARTIFACT_FOLDER)
        self.RUN_ARTIFACT_DIR = Path.joinpath(self.ARTIFACT_DIR,f"{self.RUN_TIMESTAMP}_{self.query}_{ARTIFACT_FOLDER}")
        
        
#_____________________________________________________
#Browser config 
#_____________________________________________________
class BORWSERCONFIG:
    def __init__(self,
                 projectconfig:PROJECTCONFIG,
                 ):
        #_________________________________________
        #Project Configuration____________________
        #_________________________________________
        self.query = projectconfig.query
        self.PROJECT_CONFIG = projectconfig
        self.HEADLESS = HEADLESS
        self.DEFAULT_TIMEOUT = DEFAULT_TIMEOUT
        self.GOOGLE_MAPS_URL = GOOGLE_MAPS_URL
        self.WAIT_UNTIL = WAIT_UNTIL
        self.MAPS_READY_JS = MAPS_READY_JS
        
#_____________________________________________________
#Search Config 
#_____________________________________________________

class SEARCHCONFIG:
    def __init__(self,browserconfig:BORWSERCONFIG):
        #_________________________________________
        #Search Configuration____________________
        #_________________________________________
        self.query = browserconfig.query
        self.BROWSER_CONFIG = browserconfig
        self.SEARCH_BOX_SELECTOR = SEARCH_BOX_SELECTOR
        self.SEARCH_BOX_STATE = SEARCH_BOX_STATE
        self.SEARCH_RESULTS_READY_JS = SEARCH_RESULTS_READY_JS
        self.RESULT_CARD_SELECTOR = RESULT_CARD_SELECTOR
        self.RESULT_CARD_STATE = RESULT_CARD_STATE
        self.RESULT_FEED_SELECTOR = RESULT_FEED_SELECTOR
        
#_____________________________________________________________________________________________________________        
#Extraction_Config  
#__________________________________________________________________________________________________________    
    
class EXTRATIONCONFIG:
    def __init__(self,projectconfig:PROJECTCONFIG):

        self.projectconfig = projectconfig
        self.scroll_folder_path = Path.joinpath(self.projectconfig.RUN_ARTIFACT_DIR, SCROLL_LOG_FOLDER_NAME)
        self.scroll_file_name = Path.joinpath(self.scroll_folder_path,SCROLL_FILE_NAME)
#____________________________________________________________________________________________________________
#Special_Extraction
#____________________________________________________________________________________________________________     
class SPECIALEXTRACTIONCONFIG:
    def __init__(self, projectconfig=PROJECTCONFIG):
        self.projectconfig = projectconfig
        self.scroll_folder_path = Path.joinpath(self.projectconfig.RUN_ARTIFACT_DIR,SPECIAL_SCROLL_LOG_FOLDER)
        self.scroll_file_name = Path.joinpath(self.scroll_folder_path,SPECIAL_SCROLL_FILE_NAME)
#_____________________________________________________________________________________________________________        
#CSV_FILE_WRITER
#_____________________________________________________________________________________________________________    
class CSVFILEWRITERCONFIG:
    def __init__(self,projectconfig:PROJECTCONFIG,query):
        self.projectconfig = projectconfig
        self.query = query
        self.csv_folder_path = Path.joinpath(projectconfig.RUN_ARTIFACT_DIR,CSV_FOLDER_NAME)
        self.csv_file_name = Path.joinpath(self.csv_folder_path,f"{self.query}_{CSV_FILE_NAME}")
