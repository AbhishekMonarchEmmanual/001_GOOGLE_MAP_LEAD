from pathlib import Path
from datetime import datetime
from config.config import PROJECTCONFIG
from utils.common import create_dir
from config import setting
import logging
#logfilename

class logger:
    def __init__(self,
                 project_config:PROJECTCONFIG,
                 
                 query:str):
        
        self.project_config = project_config
        self.query = query
        
        #____________________________________
        #Log Directory
        #____________________________________
        
        self.LOG_DIR = Path.joinpath(self.project_config.RUN_ARTIFACT_DIR,
                                     setting.LOG_FOLDER)
        create_dir(self.LOG_DIR)
        #____________________________________
        #LOG FILE
        #____________________________________
        self.LOG_FILE = Path.joinpath(
            self.LOG_DIR,
            f"{self.query}.log"
        )
        #____________________________________
        #Configure Logger
        #____________________________________
        
        self.logger = logging.getLogger(self.query)
        self.logger.setLevel(logging.INFO)

        handler = logging.FileHandler(self.LOG_FILE)

        formatter = logging.Formatter(
            "[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s"
        )

        handler.setFormatter(formatter)

        self.logger.addHandler(handler)