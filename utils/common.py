from pathlib import Path
import pandas as pd

#1.________FOLDER_CREATE________

def create_dir(folder_path:Path) ->Path:
    """
    Create a directory if it does not exist.

    Args:
        folder_path (Path): Complete directory path.

    Returns:
        Path: Directory Path.
    """
    
    folder_path.mkdir(
        parents=True,
        exist_ok = True
    )
    
    return folder_path

#2.________Scroll_Function_________

async def scroll_once(page, card , feed):
    """
    Scrolls to the bottom of the page until 
    all cards and feeds are loaded."""
    
    before  = await feed.evaluate("""(e) => ({
                                  top: e.scrollTop,
                                  height: e.scrollHeight,
                                  client: e.clientHeight
                                  })""")
    before["cards"] = await card.count()
    await feed.evaluate("""(e) => {
        e.scrollBy(0, 400)
    }""")
    await page.wait_for_timeout(500)
    after = await feed.evaluate("""(e) => ({
                                  top: e.scrollTop,
                                  height: e.scrollHeight,
                                  client: e.clientHeight
                                  })""")
    after["cards"] = await card.count() 
    
    return before, after

#___________________________________________________
#Wrtite scroll log to a file
#___________________________________________________

async def write_scroll_log(before, after, path):

    with open(path, "a") as f:
        f.write("## Scroll\n")
        f.write(f"Before: {before}\n")
        f.write(f"After : {after}\n")

#________________________________________________
#Dictionary for extract function
#________________________________________________
def create_empty_buisness_dictionary():
    return {
        "Name": "NA",
        "Rating": "NA",
        "Reviews": "NA",
        "Category": "NA",
        "Attributes": "NA",
        "Status": "NA",
        "Address": "NA",
        "Phone": "NA",
        "Website": "NA",
        "Visit Site" : "NA",
        "Book Online": "NA",
        "Features": "NA",
        "Action URL 1": "NA",
        "Action URL 2": "NA"  
    }