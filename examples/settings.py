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

# The normal response when tour guides are not available for a weekly tour time
NO_AVAIL_STRING = "None of these times work for me"

# The column where the form emails are located (one-based).
EMAIL_COL = 4

# The column where the tour guide names are located (one-based).
NAME_COL = 5

# The column where tour time availability is located (one-based).
AVAIL_COL = 6

# -----------------------------SATURDAY SCHEDULE INFORMATION-----------------------------

# Flag which controls if Saturday tours will be considered separately
ENABLE_SATURDAY = True

# NOTE: The remaining fields in this section are OPTIONAL unless Saturday scheduling is enabled

# The column where NOT FREE requests are located (one-based).
SATURDAY_UNAVAIL_COL = 8

# The column where Saturday tours are ranked (one-based).
SATURDAY_RANK_COL = 10

# If set to False, will assign guides until all Saturdays are staffed.
ALLOW_UNDERSTAFFED_SATURDAYS = True

# --------------------------------DATA OUTPUT INFORMATION--------------------------------

# The path where the tour time Excel sheet should be located.
MAIN_DATA_PATH = "out/tour_times.xlsx"

# The path where the Saturday tour times should be located.
SATURDAY_DATA_PATH = "out/tour_times_saturday.xlsx"

# -----------------------------------EMAIL INFORMATION-----------------------------------

# The subject for emails sent to all tour times.
TO_TIME_SUBJECT = "[TG] Your New Tour Time!"

SATURDAY_SUBJECT = "[TG] Your Saturday Tour Time!"

# The message body for emails sent to all tour times.
def get_to_time_body(time_text: str) -> str:
    return "Hi everyone!<br><br>Without further ado, we're happy to announce that your tour \
time for the fall 2026 semester will be: <b>" + time_text + "</b><br><br>Please let Jared \
or anyone on C-Team know if you have any questions, or if you can no longer make this time. \
Also, <b>PLEASE</b> let us know if you can't make your time throughout the semester and we'll do \
our best to find you a new time.<br><br>That's it from us for now! C-Team adores you all!<br>\
Jared, Annie, Gwyn, Natalie, and Maya<br>Jared's Cell: (646) 530-4476"


def get_to_saturday_time_body(time_text: str) -> str:
    return "Hi everyone!<br><br>Without further ado, we're happy to announce that your Saturday \
tour time for the fall 2026 semester will be: <b>" + time_text + "</b><br><br>Please let Jared \
or anyone on C-Team know if you have any questions, or if you can no longer make this time. \
Also, <b>PLEASE</b> let us know if you can't make your time throughout the semester and we'll do \
our best to find you a new time.<br><br>That's it from us for now! C-Team adores you all!<br>\
Jared, Annie, Gwyn, Natalie, and Maya<br>Jared's Cell: (646) 530-4476"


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
TO_GUIDE_SUBJECT = "[TG] Your Assigned Tour Times!"

# The subject for emails sent to tour guides that did not meet the scheduling criteria
BALK_SUBJECT = "[TG] Scheduling Error"

# The message body for emails sent to all tour times.
def get_to_guide_body(guide_name: str, times: str) -> str:
    return "Hi!<br><br>This email contains your tour time information for the Fall 2026 semester. \
Get hype!<br>Here is the information on file:<br><br>Name: <b>" + guide_name + "</b><br>Assigned \
tour times: <b>" + times + "</b><br><br>Please let Jared (or anyone on C-Team) know <b>as soon as \
possible</b> if your schedule changes. We'll do our best to find you other times that work. \
<br><br>That's it from us for now! Please reach out if you need anything!<br>Jared, Annie, Gwyn, \
Natalie and Maya<br>Jared's Cell: (646) 530-4476"


def get_to_guide_saturday_only_body(guide_name: str, time: str) -> str:
    return "Hi!<br><br>This email contains your Saturday tour time for the Fall 2026 semester. \
Get hype! <br>Here is the information on file:<br><br>Name: <b>" + guide_name + "</b><br>Assigned \
Saturday tour time: <b>" + time + "</b><br><br>Please let Jared (or anyone on C-Team) know <b>as \
soon as possible</b> if your schedule changes. We'll do our best to find you other times that work.\
<br><br><b>NOTE:</b> You should have received another email with your weekday tour time. This is \
<b>NOT</b> your only tour time.<br><br>That's it from us for now! Please reach out if you need \
anything!<br>Jared, Annie, Gwyn, Natalie and Maya<br>Jared's Cell: (646) 530-4476"

# The message to send to guides that did not meet the scheduling criteria
def get_to_guide_balked_assign(issue_weekday: bool, issue_saturday: bool) -> str:
    custom: str = ""
    if issue_saturday and issue_weekday:
        custom = "both weekday and Saturday tour times"
    elif issue_saturday:
        custom = "a Saturday tour time"
    elif issue_weekday and ENABLE_SATURDAY:
        custom = "a weekday tour time"
    elif issue_weekday and TARGET_NUM_TIMES == 1:
        custom = "a tour time"
    else:
        custom = "a weekday tour time or the proper number of weekday tour times"
        
    return "Hi!<br><br>This email is a warning message regarding your scheduling for tour times \
this semester. Based on your schedule, we were unable to properly assign you to \
<b>" + custom + "</b>. <br><br>You may still get automated emails relating to tour times you were \
assigned to. Even if you get assignments, you should <b>reach out to C-Team ASAP</b>, if you \
haven't already, to discuss your conflict. We want to make sure our guides are taken care of and\
that nobody is left behind because of your schedule. Email or text is fine for us!<br><br> We look \
forward to hearing from you soon!<br>Jared, Annie, Gwyn, Natalie and Maya<br>Jared's Cell: \
(646) 530-4476"

# ---------------------------------TOUR TIME INFORMATION--------------------------------

# The data for each tour time. Must exactly match the checkboxes in the availability form.
# See README for formatting instructions.
TOUR_DATA = [
    {
        "id": 0,
        "time" : "Monday 9:30am",
        "date" : None,
        "times_given" : 7,
        "max_visitors" : 170,
        "exclude" : []
    },
    {
        "id" : 1,
        "time" : "Tuesday 9:30am",
        "date" : None,
        "times_given" : 3,
        "max_visitors" : 170,
        "exclude" : []
    },
    {
        "id" : 2,
        "time" : "Wednesday 9:30am",
        "date" : None,
        "times_given" : 2,
        "max_visitors" : 170,
        "exclude" : []
    },
    {
        "id" : 3,
        "time" : "Thursday 9:30am",
        "date" : None,
        "times_given" : 2,
        "max_visitors" : 170,
        "exclude" : []
    },
    {
        "id" : 4,
        "time" : "Friday 9:30am",
        "date" : None,
        "times_given" : 9,
        "max_visitors" : 240,
        "exclude" : [5, 6]
    },
    {
        "id" : 5,
        "time" : "Friday 3:00pm",
        "date" : None,
        "times_given" : 6,
        "max_visitors" : 240,
        "exclude" : [4, 6]
    },
    {
        "id" : 6,
        "time" : "Friday 4:30pm",
        "date" : None,
        "times_given" : 4,
        "max_visitors" : 170,
        "exclude" : [4, 5]
    }
]

# OPTIONAL: The data to be used on Saturday tour times. Should only be used if weekly tour times 
# are being assigned simultaneously. Also, must include dates.
TOUR_DATA_SATURDAY = [
    {
        "id" : 0,
        "time" : "9/19 10:45am",
        "date" : "09/19/2026",
        "times_given" : 1,
        "max_visitors" : 170,
        "exclude" : [1]
    },
    {
        "id" : 1,
        "time" : "9/19 12:15pm",
        "date" : "09/19/2026",
        "times_given" : 1,
        "max_visitors" : 170,
        "exclude" : [0]
    },
    {
        "id" : 2,
        "time" : "9/26 10:45am",
        "date" : "09/26/2026",
        "times_given" : 1,
        "max_visitors" : 284,
        "exclude" : []
    },
    {
        "id" : 3,
        "time" : "10/3 10:45am",
        "date" : "10/03/2026",
        "times_given" : 1,
        "max_visitors" : 284,
        "exclude" : []
    },
    {
        "id" : 4,
        "time" : "10/17 10:45am",
        "date" : "10/17/2026",
        "times_given" : 1,
        "max_visitors" : 170,
        "exclude" : [5]
    },
    {
        "id" : 5,
        "time" : "10/17 12:15pm",
        "date" : "10/17/2026",
        "times_given" : 1,
        "max_visitors" : 170,
        "exclude" : [4]
    },
    {
        "id" : 6,
        "time" : "10/31 10:45am",
        "date" : "10/31/2026",
        "times_given" : 1,
        "max_visitors" : 170,
        "exclude" : []
    },
    {
        "id" : 7,
        "time" : "11/7 10:45am",
        "date" : "11/07/2026",
        "times_given" : 1,
        "max_visitors" : 170,
        "exclude" : [8]
    },
    {
        "id" : 8,
        "time" : "11/7 12:15pm",
        "date" : "11/07/2026",
        "times_given" : 1,
        "max_visitors" : 170,
        "exclude" : [7]
    },
]

# ---------------------------------DATA VERIFICATION (DO NOT EDIT)--------------------------------
if MIN_GROUP_SIZE > MAX_GROUP_SIZE:
    raise ValueError("Minimum group size cannot exceed maximum")

if ENABLE_SATURDAY and TARGET_NUM_TIMES > 1:
    raise RuntimeError("Cannot simulatenously provide for Saturday times and non-weekly schedule.")