# Author: Jared Contant
# Since: 2026-05-10
# Description: Contains the parameters used to extract data and schedule tour guides

# --------------------------------SCHEDULE INFORMATION--------------------------------

# The number of tour times to assign to each tour guide.
TARGET_NUM_TIMES = 1

# The maximum allowable size for a tour group. Used to calculate assignment scores.
# (This is the important one)
MAX_GROUP_SIZE = 40

# The minimum size for a tour group. Notifies about overstaffing. (advisory only)
MIN_GROUP_SIZE = 20

# -------------------------------DATA EXTRACT INFORMATION-------------------------------

# The path to the availability form
AVAIL_FORM_PATH = "data/availability.xlsx"

# The split character used to deleniate responses in the availabile times column.
AVAIL_SPLIT_CHAR = ";"

# The column where the form emails are located (one-based).
EMAIL_COL = 3

# The column where the tour guide names are located (one-based).
NAME_COL = 5

# The column where tour time availability is located (one-based).
AVAIL_COL = 6

# --------------------------------DATA OUTPUT INFORMATION--------------------------------

# The path where the tour time Excel sheet should be located.
OUT_DATA_PATH = "out/tour_times.xlsx"

# -----------------------------------EMAIL INFORMATION-----------------------------------

# The subject for emails sent to all tour times.
TO_TIME_SUBJECT = "Your New Tour Time!"


# The message body for emails sent to all tour times.
def get_to_time_body(time_text: str) -> str:
    return "Hi everyone!<br><br>Without further ado, we're happy to announce that your tour \
time for the fall 2026 semester will be: <b>" + time_text + "</b><br><br>Please let Jared \
or anyone on C-Team know if you have any questions, or if you can no longer make this time. \
Also, <b>PLEASE</b> let us know if you can't make your time throughout the semester and we'll do \
our best to find you a new time.<br><br>That's it from us for now! C-Team adores you all!<br>\
Jared, Annie, Gwyn, Natalie, and Maya"


# The addresses to cc on emails sent to all tour times
CC_FIELD_EMAILS = [
    "jared.m.contant@vanderbilt.edu",
    "megan.vargas@vanderbilt.edu", 
    "naomi.porter@vanderbilt.edu",
    "anna.r.mcguire@vanderbilt.edu",
    "natalie.f.do.amaral@vanderbilt.edu",
    "gwyneth.l.frei@vanderbilt.edu",
    "maya.t.eid@vanderbilt.edu"]

# The subject for emails sent to all tour guide.
TO_GUIDE_SUBJECT = "Your Assigned Tour Times!"


# The message body for emails sent to all tour times.
def get_to_guide_body(guide_name: str, times: str) -> str:
    return "Hi!<br><br>This email contains your tour time information for the Fall 2026 semester. \
Get hype!<br>Here is the information on file:<br><br>Name: <b>" + guide_name + "</b><br>Assigned \
tour times: <b>" + times + "</b><br><br>Please let Jared (or anyone on C-Team) know <b>as soon as \
possible</b> if your schedule changes. We'll do our best to find you other times that work. \
<br><br>That's it from us for now! Please reach out if you need anything!<br>Jared, Annie, Gwyn, \
Natalie and Maya"

# ---------------------------------TOUR TIME INFORMATION--------------------------------

# The data for each tour time. Must exactly match the checkboxes in the availability form.
# See README for formatting instructions.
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