# Author: Jared Contant
# Since: 2026-05-06
# Description: Handles the Excel operations for reading tour guides from an availability list and 
#              sending scheduled tour times back to an excel file

import openpyxl
from tour_guide import TourGuide
from tour_time import TourTime
from settings import AVAIL_FORM_PATH, AVAIL_SPLIT_CHAR, EMAIL_COL, AVAIL_COL, NAME_COL
from settings import ENABLE_SATURDAY, SATURDAY_RANK_COL, SATURDAY_UNAVAIL_COL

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
        availability = [t.strip() for t in availability if t.strip()]
        # Note that this line may be edited to allow for restriction based on if the guide is 
        # allowed to give a co-lead
        if row[NAME_COL].value is not None:
            if not ENABLE_SATURDAY:
                guides.append(TourGuide(str(row[NAME_COL].value).strip(), 
                                str(row[EMAIL_COL].value).strip(), availability, True))
            else:
                sat_rank = str(row[SATURDAY_RANK_COL].value).strip().split(AVAIL_SPLIT_CHAR)
                unavail_sat = str(row[SATURDAY_UNAVAIL_COL].value).strip().split(AVAIL_SPLIT_CHAR)
                guides.append(TourGuide(str(row[NAME_COL].value).strip(), 
                                str(row[EMAIL_COL].value).strip(), availability, True, 
                                unavail_sat, sat_rank))
    
    print("[INFO] " + str(len(guides)) + " tour guides discovered!")
    
    return guides

def generate_out_excel(times: list[TourTime], file_path: str) -> None:
    book = openpyxl.Workbook()
    sheet = book.active
    
    print("[INFO] Generating excel...")
    max_num_guides = 0
    for time in times:
        max_num_guides = max(max_num_guides, time.num_guides_assigned())
    
    # Set up guide labels
    for i in range(max_num_guides):
        sheet.cell(1, 2 + i, f"Guide {i + 1}") # type: ignore
    
    # Set up tour time labels and guides
    for i in range(len(times)):
        sheet.cell(2 + i * 2, 1, times[i].get_time_date()) # type: ignore
        for j in range(len(times[i].get_assigned_guides())):
            sheet.cell(2 + i * 2, j + 2, times[i].get_assigned_guides()[j].get_last_first()) # type: ignore
    
    print("[INFO] Done generating excel!")
    book.save(file_path)
    print("[INFO] File successfully saved at " + file_path + "!")
