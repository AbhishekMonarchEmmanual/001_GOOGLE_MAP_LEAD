import os, sys
import pandas as pd 
from pathlib import Path
from config.config import CSVFILEWRITERCONFIG
from config.setting import *
from config.artifact import csv_writer_artifact
from utils.common import *
from logger.logger import logger
from logger.scrapper_exception import ScraperException
class CSVFILEWRITER:
    def __init__(self,csvfilewriterconfig:CSVFILEWRITERCONFIG,logger:logger):
        self.csvfilewriterconfig = csvfilewriterconfig
        self.folder_path = csvfilewriterconfig.csv_folder_path
        self.csv_file_name = csvfilewriterconfig.csv_file_name
        self.logger = logger

    def csv_file_writer(self,file:dict):
        try:
            
            self.logger.logger.info(f"CREATION OF FOLDER")
            create_dir(self.folder_path)
            self.logger.logger.info(f"folder created Path : {self.folder_path}")
            df = pd.DataFrame(file)
            df.to_csv(self.csv_file_name, index= False)
            self.logger.logger.info(f"FILE CREATED : {self.csv_file_name}")
            csv_file_artifact = csv_writer_artifact(csv_file_path=self.csv_file_name)
            return csv_file_artifact.csv_file_path
        except Exception as e:
            self.logger.logger.error(ScraperException(error=e,error_details=sys))
            raise ScraperException(error=e, error_details=sys)
        
            

