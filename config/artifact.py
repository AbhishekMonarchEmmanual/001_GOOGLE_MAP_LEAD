from dataclasses import dataclass

@dataclass
class scroll_artifact:
    scroll_filepath:str
    
@dataclass
class special_scroll_artifact:
    scroll_filepath:str

@dataclass
class csv_writer_artifact:
    csv_file_path:str