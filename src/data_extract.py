# Author: Jared Contant
# Since: 2026-05-06
# Description: Handles the Excel operations for reading tour guides from an availability list

import openpyxl
from tour_guide import TourGuide

AVAIL_FORM_PATH = "data/availability.xlsx"
AVAIL_SPLIT_CHAR = ";"
EMAIL_COL = 4
NAME_COL = 5
AVAIL_COL = 9


def get_tour_guides() -> list[TourGuide]:
    """Gets a list of tour guides based on the availability form, turning the data into a list of 
    tour guide objects. The excel file and the columns from which to draw data are modifiable above
    this function in data_extract.py

    Returns:
        list[TourGuide]: A list of the tour guide objects discovered in the given excel file.
    """
    book = openpyxl.load_workbook(AVAIL_FORM_PATH)
    sheet = book.active
    print("[INFO] Excel workbook opened!")
    
    print("[INFO] Reading tour guide data...")
    guides = []
    for row in sheet.iter_rows(min_row=2, max_row=sheet.max_row): # type: ignore
        availability = str(row[AVAIL_COL]).strip().split(AVAIL_SPLIT_CHAR)
        for time in availability:
            time = time.strip()
        # Note that this line may be edited to allow for restriction based on if the guide is 
        # allowed to give a co-lead
        guides.append(TourGuide(str(row[NAME_COL]), str(row[EMAIL_COL]), availability, True))
    
    print("[INFO] " + str(len(guides)) + " tour guides discovered!")
    
    return guides


