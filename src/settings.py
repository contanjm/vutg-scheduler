# Author: Jared Contant
# Since: 2026-05-10
# Description: Contains the parameters used to extract data and schedule tour guides

# --------------------------------SCHEDULE INFORMATION--------------------------------

TARGET_NUM_TIMES = 1

MAX_GROUP_SIZE = 40

MIN_GROUP_SIZE = 20

# -------------------------------DATA EXTRACT INFORMATION-------------------------------

AVAIL_FORM_PATH = "data/availability.xlsx"

AVAIL_SPLIT_CHAR = ";"

EMAIL_COL = 3

NAME_COL = 5

AVAIL_COL = 6

# --------------------------------DATA OUTPUT INFORMATION--------------------------------

OUT_DATA_PATH = "out/tour_times.xlsx"

# ---------------------------------TOUR TIME INFORMATION--------------------------------

TOUR_DATA = [
    {
        "id": 0,
        "time" : "Monday 9:30am",
        "date" : None,
        "times_given" : 7,
        "max_visitors" : 164,
        "exclude" : []
    },
    {
        "id" : 1,
        "time" : "Tuesday 9:30am",
        "date" : None,
        "times_given" : 7,
        "max_visitors" : 164,
        "exclude" : []
    },
    {
        "id" : 2,
        "time" : "Thursday 9:30am",
        "date" : None,
        "times_given" : 5,
        "max_visitors" : 164,
        "exclude" : []
    },
    {
        "id" : 3,
        "time" : "Friday 9:30am",
        "date" : None,
        "times_given" : 7,
        "max_visitors" : 164,
        "exclude" : [4]
    },
    {
        "id" : 4,
        "time" : "Friday 3:00pm",
        "date" : None,
        "times_given" : 5,
        "max_visitors" : 164,
        "exclude" : [3]
    },
    {
        "id" : 5,
        "time" : "Saturday 10:45am",
        "date" : None,
        "times_given" : 5,
        "max_visitors" : 265,
        "exclude" : []
    },
]