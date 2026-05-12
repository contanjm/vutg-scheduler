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


# -----------------------------------EMAIL INFORMATION-----------------------------------

TO_TIME_SUBJECT = "Your New Tour Time!"

def get_to_time_body(time_text: str) -> str:
    return "Hi everyone!<br><br>Without further ado, we're happy to announce that your tour \
time for the fall 2026 semester will be: <b>" + time_text + "</b><br><br>Please let Jared \
or anyone on C-Team know if you have any questions, or if you can no longer make this time. \
Also, <b>PLEASE</b> let us know if you can't make your time throughout the semester and we'll do \
our best to find you a new time.<br><br>That's it from us for now! C-Team adores you all!<br>\
Jared, Annie, Gwyn, Natalie, and Maya"

TO_FIELD_EMAILS = ["jared.m.contant@vanderbilt.edu"]

CC_FIELD_EMAILS = [
    "megan.vargas@vanderbilt.edu", 
    "naomi.porter@vanderbilt.edu",
    "anna.r.mcguire@vanderbilt.edu",
    "natalie.f.do.amaral@vanderbilt.edu",
    "gwyneth.l.frei@vanderbilt.edu",
    "maya.t.eid@vanderbilt.edu"]

TO_GUIDE_SUBJECT = "Your Assigned Tour Times!"

def get_to_guide_body(guide_name: str, times: str) -> str:
    return "Hi!<br><br>This email contains your tour time information for the Fall 2026 semester. \
Get hype!<br>Here is the information on file:<br><br>Name: <b>" + guide_name + "</b><br>Assigned \
tour times: <b>" + times + "</b><br><br>Please let Jared (or anyone on C-Team) know <b>as soon as \
possible</b> if your schedule changes. We'll do our best to find you other times that work. \
<br><br>That's it from us for now! Please reach out if you need anything!<br>Jared, Annie, Gwyn, \
Natalie and Maya"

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