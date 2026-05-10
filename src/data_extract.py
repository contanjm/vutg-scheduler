# Author: Jared Contant
# Since: 2026-05-06
# Description: Handles the Excel operations for reading tour guides from an availability list

import openpyxl
from tour_guide import TourGuide
from settings import AVAIL_FORM_PATH, AVAIL_SPLIT_CHAR, EMAIL_COL, AVAIL_COL, NAME_COL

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
        availability = str(row[AVAIL_COL].value).strip().split(AVAIL_SPLIT_CHAR)
        for time in availability:
            time = time.strip()
            if time == "":
                availability.remove(time)
        # Note that this line may be edited to allow for restriction based on if the guide is 
        # allowed to give a co-lead
        if row[NAME_COL].value is not None:
            guides.append(TourGuide(str(row[NAME_COL].value).strip(), 
                                    str(row[EMAIL_COL].value).strip(), availability, True))
    
    print("[INFO] " + str(len(guides)) + " tour guides discovered!")
    
    return guides
