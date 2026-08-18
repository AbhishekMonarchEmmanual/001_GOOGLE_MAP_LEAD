# settings.py
#------------------------------------
#PROJECTCONFIG
#------------------------------------
ARTIFACT_FOLDER = "artifacts"

LOG_FOLDER = "logs"

CSV_FOLDER = "csv"

SCREENSHOT_FOLDER = "screenshots"

DOWNLOAD_FOLDER = "downloads"

HEADLESS = False

DEFAULT_TIMEOUT = 0

# ==========================================================
# Browser Configuration
# ==========================================================

HEADLESS = False

DEFAULT_TIMEOUT = 0

GOOGLE_MAPS_URL = (
    "https://www.google.com/maps"
)

WAIT_UNTIL = (
    "domcontentloaded"
)

MAPS_READY_JS = """
() => window.location.pathname.startsWith('/maps/@')
"""

# ==========================================================
# Search Configuration
# ==========================================================

SEARCH_BOX_SELECTOR = 'input[name="q"]'
SEARCH_BOX_STATE = "visible"

SEARCH_RESULTS_READY_JS = """
() => window.location.pathname.startsWith('/maps/search/')
"""

RESULT_CARD_SELECTOR = "div[role='article']"
RESULT_CARD_STATE = "visible"

RESULT_FEED_SELECTOR = "div[role='feed']"

#==========================================================
# Extraction Configuration
#==========================================================
NAME_CARD_LOCATOR = ".qBF1Pd"
RATING_CARD_LOCATOR = ".MW4etd"
REVIEWS_CARD_LOCATOR = ".UY7F9"
PHONE_LOCATOR = ".UsdlK"
WEBSITE_LOCATOR = 'a[data-value="Website"]'
VISIT_SITE_LOCATOR = 'a:has-text("Visit site")'
BOOK_ONLINE_LOCATOR = 'a:has-text("Book online")'
FEATURES_LOCATOR = ".qty3Ue"
SCROLL_LOG_FOLDER_NAME = "SCROLLS"
SCROLL_FILE_NAME = "Scroll.md"

#==========================================================
#Special Extraction Configuration
#==========================================================
SPECIAL_SCROLL_LOG_FOLDER = "Special_Scroll_log"
SPECIAL_SCROLL_FILE_NAME = "Scroll.md"
CARD_CLICK_TIMEOUT = 3000

DETAIL_PANEL_TIMEOUT = 3000
X = 0
Y = 500
#==========================================================
# Extraction Configuration
#==========================================================
CSV_FOLDER_NAME = "CSV_FILE"
CSV_FILE_NAME = "google_maps_lead.csv"
