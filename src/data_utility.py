# Author: Jared Contant
# Since: 2026-05-06
# Description: Handles the Excel operations for reading tour guides from an availability list and 
#              sending scheduled tour times back to an excel file

import openpyxl
from tour_guide import TourGuide
from tour_time import TourTime
from settings import AVAIL_FORM_PATH, AVAIL_SPLIT_CHAR, EMAIL_COL, AVAIL_COL, NAME_COL, NO_AVAIL_STRING
from settings import ENABLE_SATURDAY, SATURDAY_RANK_COL, SATURDAY_UNAVAIL_COL, TOUR_DATA, TOUR_DATA_SATURDAY

def get_tour_guides() -> list[TourGuide]:
    """Gets a list of tour guides based on the availability form, turning the data into a list of 
    tour guide objects. The excel file and the columns from which to draw data are modifiable above
    this function in data_extract.py

    Returns:
        list[TourGuide]: A list of the tour guide objects discovered in the given excel file.
    
    Raises:
        RuntimeError: If a tour guide's saturday rank does not exactly match the set of all
        saturday tour times found in settings.py
    """
    book = openpyxl.load_workbook(AVAIL_FORM_PATH)
    sheet = book.active
    print("[INFO] Excel workbook opened!")
    
    print("[INFO] Reading tour guide data...")
    guides: list[TourGuide] = []
    allowed_times: list[str] = [t["time"] for t in TOUR_DATA]
    
    for row in sheet.iter_rows(min_row=2, max_row=sheet.max_row): # type: ignore
        # Get important info
        availability = str(row[AVAIL_COL - 1].value).strip().split(AVAIL_SPLIT_CHAR)
        
        # Ensure no bad times added
        for time in availability.copy():
            if not time.strip():
                availability.remove(time)
            elif time.strip() not in allowed_times:
                availability.remove(time)
                # Only warn if this isn't the normal unavailable string
                if not time.strip() == NO_AVAIL_STRING:
                    print(f"[WARN] Availability at \"{time}\" ignored for {row[NAME_COL - 1].value}\
 due to no matching tour times with this name.")
        
        availability = [t.strip() for t in availability]
        
        # Note that this line may be edited to allow for restriction based on if the guide is 
        # allowed to give a co-lead
        if row[NAME_COL - 1].value is not None:
            if not ENABLE_SATURDAY:
                guides.append(TourGuide(str(row[NAME_COL - 1].value).strip(), 
                                str(row[EMAIL_COL - 1].value).strip(), availability, True))
            else:
                allowed_times_sat: list[str] = [t["time"] for t in TOUR_DATA_SATURDAY]
                unavail_sat = str(row[SATURDAY_UNAVAIL_COL - 1].value).strip().split(AVAIL_SPLIT_CHAR)
                sat_rank = str(row[SATURDAY_RANK_COL - 1].value).strip().split(AVAIL_SPLIT_CHAR)
                
                # If we're not unavailable, then ignore everyone
                if len(unavail_sat) == 1 and unavail_sat[0] == "None":
                    unavail_sat = []
                
                # Verify that all saturdays from the form are actually tour times
                for time in unavail_sat.copy():
                    if not time.strip():
                        unavail_sat.remove(time)
                    elif time.strip() not in allowed_times_sat:
                        unavail_sat.remove(time)
                        print(f"[WARN] Saturday block at \"{time}\" ignored for\
 {row[NAME_COL - 1].value} due to no matching Saturday times with this name.")
                
                # Verify that all rankings are actually tour times
                for time in sat_rank.copy():
                    if not time.strip():
                        sat_rank.remove(time)
                    elif time.strip() not in allowed_times_sat:
                        sat_rank.remove(time)
                        print(f"[WARN] Saturday rank at \"{time}\" ignored for\
 {row[NAME_COL - 1].value} due to no matching Saturday times with this name.")
                
                unavail_sat = [t.strip() for t in unavail_sat]
                sat_rank = [t.strip() for t in sat_rank]
                
                # Make sure the number of ranks is the same
                if (len(sat_rank) != len(TOUR_DATA_SATURDAY) or 
                    set(sat_rank) != set(allowed_times_sat)):
                    raise RuntimeError(f"[ERROR] Ranked times do not exactly match the available\
 Saturday times for {row[NAME_COL - 1].value}. Please ensure the form requires all Saturday times\
 to be ranked.")
                
                # Actually create the tour guide
                guides.append(TourGuide(str(row[NAME_COL - 1].value).strip(), 
                                str(row[EMAIL_COL - 1].value).strip(), availability, True, 
                                unavail_sat, sat_rank))
    
    print("[INFO] " + str(len(guides)) + " tour guides discovered!")
    
    return guides

def generate_out_excel(times: list[TourTime], file_path: str) -> None:
    """Creates an Excel sheet which lists all provided tour times and the guides currently
    scheduled to give that time in Last Name, First Name format.

    Args:
        times (list[TourTime]): The list of TourTimes to place in the Excel file.
        file_path (str): The path at which to save the Excel file.
    """
    book = openpyxl.Workbook()
    sheet = book.active
    
    print("[INFO] Generating excel...")
    max_num_guides = 0
    for time in times:
        max_num_guides = max(max_num_guides, time.num_guides_assigned())
    
    # Set up guide labels
    for i in range(max_num_guides):
        sheet.cell(1, 3 + i, f"Guide {i + 1}") # type: ignore
    
    sheet.cell(1, 2, "CapScore") # type: ignore
    
    # Set up tour time labels and guides
    for i in range(len(times)):
        sheet.cell(2 + i * 2, 1, times[i].get_time_date()) # type: ignore
        sheet.cell(2 + i * 2, 2, times[i].get_capacity_score()) # type: ignore
        for j in range(len(times[i].get_assigned_guides())):
            sheet.cell(2 + i * 2, j + 3, times[i].get_assigned_guides()[j].get_last_first()) # type: ignore
        
    
    print("[INFO] Done generating excel!")
    book.save(file_path)
    print("[INFO] File successfully saved at " + file_path + "!")
