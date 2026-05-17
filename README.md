# vutg-scheduler

A scheduling algorithm to automatically place tour guides at the proper tour time throughout a
given period of time in the year. More information to come in this file as the code and
implementation details are fleshed out.

Supported OS: Mac is fully supported. Other OS types are supported, but the email client is not
available for non-mac users.

## Credits and License

## Download Instructions

1. Download the vutg-scheduler folder via git pull or ssh.

2. Create directories: out, data.

*Note: Ensure the files are located on your local machine, not in a OneDrive folder.*

## Setup Instructions

### Part 1: Availability Form

1. Create a Google/Microsoft form. Ensure the "collect email" and "limit to one response" options
are enabled. Duplicate responses WILL create errors in scheduling.

2. Ensure the following fields are included in the form:

    - Full name
    - Availability (with a dropdown menu). Users should not be able to type in availability. Match
    must be exact. **NOTE:** You should include the start times for all available tour times, even
    if they are close together and spaced out over several weeks. You should not include duplicate
    entries for tour times that take place across several weeks with the same start time.

3. Make sure the availability is listed with a day of the week and time. Take note of the different
options and ensure there are no trailing spaces. It will be important to copy the names exactly.
The format should be something like `Monday 9:30am` or `Saturday 10:45am`. These must exactly match
the times found in the `TOUR_DATA` list (see [tour time data](#part-5-tour-time-data)).

### Part 2: Scheduling Parameters

Scheduling paramaters are set in `src/settings.py`. Each field in the file has a description with a
comment (denoted by a '#' at the font of the line). More detailed descriptions can be found below.

1. **TARGET_NUM_TIMES:** Holds the number of tour times to assign to each guide during scheduling.
For weekly tour times, this should always be set to 1. If the number is >1, there may be cases
where a tour guide is not be assigned to the required number of tour times. In these cases, the
program will notify the user that that guide could not be assigned. See [Run Instructions](#run-instructions) for more information. A guide not being assigned to the required number of
times is referred to as "balking" throughout the document.

2. **MAX_GROUP_SIZE:** Holds the maximum tour group size that any tour guide should be allowed to
have. This variable determines how high of a priority each tour time is given as guides are
distributed. The capacity scores are calculated via the following equation: `max_visitors/ num_guides_assigned / MAX_GROUP_SIZE` If this parameter is not met for all tour times, the log
will alert the user during scheduling.

3. **MIN_GROUP_SIZE:** Determines the threshold at which to alert the user that one or more tour
time(s) has received so many guides as to make the maximum group size very small. This field is
advisory only, and does not affect how the program assigns guides.

### Part 3: Excel Parameters

Program paramaters are set in `src.settings.py`. Each field in the file has a description with a
comment (denoted by a '#' at the font of the line). More detailed descriptions can be found below.

1. **AVAIL_FORM_PATH:** The path to the availability form. Paths can be relative to the root folder
of the project (where this document is located) or absolute. For clarity, I'd recommend placing
the availability form in a directory, usually called `data` by convention. Then, your path might
look something like `data/availability.xlsx`.

2. **AVAIL_SPLIT_CHAR:** The character used to split different responses under the availability
dropdown question. For microsoft forms, that character is usually ";", but this could depend on
your settings and the software you use. This must be set correctly for tour guide availability to
properly populate.

3. **EMAIL_COL:** The column (one-based) where tour guide emails are located. You should always opt
for the automatic collection column if available to avoid user errors and possible trailing spaces.
When in doubt, the automatic collection column is the leftmost (lowest index) column where emails
are located.

4. **NAME_COL:** The column (one-based) where the names of tour guides are located. Again, it is
recommended to use the automatic collection column for names when available.

5. **AVAIL_COL:** The column where tour guide availability is located. All availability for one
guide must be located in one cell and be separated by the `AVAIL_SPLIT_CHAR`.

6. **OUT_DATA_PATH:** The path at which to save the final schedule (in Excel format). Like the
availability form, the convention is to place this file in a directory called `out`. This would
make the final path look somehting like `out/schedule.xlsx`.

### Part 4: Email Data

Program paramaters are set in `src.settings.py`. Each field in the file has a description with a
comment (denoted by a '#' at the font of the line). More detailed descriptions can be found below.
Email data is split into the parameters used for "to all guides" emails and "to all tour times"
emails. Usage will depend on the selected email mode during run (see [Run Instructions](#run-instructions)).

**NOTE:** You should ensure that *both* the to all guides and to all times emails are set up
regardless of which you intend to use. You will thus ensure that correct-looking emails are sent
even if you choose the wrong option by mistake.

1. **TO_TIME_SUBJECT:** The email subject for "to all tour times" emails.

2. `get_to_time_body(time_text: str)`: Returns the message body for "to all tour times" emails.
Note that HTML interpretation is used when creating the message. You can use \<b> for bold, \<br>
to return a line, \<i> for italics, and so on. You can get more information about HTML formatting
codes by looking at `example/settings.py`, or at [this website](https://www.w3schools.com/html/html_formatting.asp) In order to place the information about the tour time in the email, you must
end the quote, add the time_text, then add the remaining text in quotes. An example of including
the text would be: `"Your tour is: " + time_text + "! More info..."`. Again, see the example
settings file for more information.

3. **CC_FIELD_EMAILS:** The emails to cc on all "to all tour times" emails. Should include you and
other exec members who this pertains to (c-team).

4. **TO_GUIDE_SUBJECT:** The email subject for "to all tour guides" emails.

5. `get_to_guide_body(guide_name: str, times: str)`: Returns the message body for "to all tour
guides" emails. The same rules about HTML formatting apply (see #2 above). The guide name is just
the guide's full name as entered. The times variable is just a list of all their assigned tour
times separated by commas.

### Part 5: Tour Time Data

The dictionary list called `TOUR_DATA` at the end of `settings.py` holds critical information about
each tour time which is used for scheduling. `TOUR_DATA` is a list of dictionaries, each of which
holds a consistent format which is intepreted as the program runs. See `example/settings.py` for
an example of how it should look. For more information about python dictionaries, visit
[this link](https://www.w3schools.com/python/python_dictionaries.asp).

Tour times can either be weekly or one-time occurrences. If a tour time is weekly, the date field
should be set to `None`. If non-weekly times are used, each occurrence of a tour time must be
included.

Required fields for the dictionary:

1. `"id" : int` Holds the sequential id number of this tour time. Must be unique.

2. `"time" : str` Holds the day of the week and time this tour takes place. Must **EXACTLY** match
the times listed in the [availability form](#part-1-availability-form).

3. `"date" : str | None` Holds the date when this tour time will take place. Should be set to
`None` if the tour time is weekly.

4. `"times given" : int` Holds the number of times this tour time will be given (if the times are
weekly). (Currently does not affect scheduling)

5. `"max_visitors" : int` The maximum number of visitors that could possibly show up to this tour
time. Should be approximately sized to the venues used. See the
[maximums for common venues](max_visitors_per_venue.xlsx) for more information.

6. `"exclude" : list[int]` The tour times which should not be allowed if a tour guide is assigned
to this tour time. This feature should be used only when the tour times physically conflict with
one another (i.e. Saturday 9:30 and Saturday 10:45) or when tour times are given on the same day to
avoid overburdening guides. Obviously, this field is irrelevant if tour guides are only assigned to
one tour time.

## Run Instructions

### External Dependencies

You must download the latest version of python to run this program. You can find download
instructions for your operating system on [the Python website](https://www.python.org/downloads/).
Follow the installation instructions until the process is complete. Use default options when
available.

You must then install several libraries to ensure the program can run properly. First, check if
pip (the Python install client) is downloaded. Open Command Prompt on Windows or Terminal on Mac.
Type `pip --version`, then press enter. You should see the version pop up. If not, you'll need to
install pip separately. You can do that by follwing the
[pip install instructions](https://pip.pypa.io/en/stable/installation/).

Then, run the following command to install all the dependences for this program:
`pip install openpyxl appscript mactypes`

Wait for the installation to complete on all modules, then you should be good to go.

### Executing the Program

When you are ready to run the program, you may either run the program directly from the command
line, or use the provided run programs in the root directory (where this document is located).

**For Mac:** Before running the program for the first time, open terminal and type `chmod +x`,
followed by a space. Then, drag the file called `run.sh` into the terminal window and press return.
Then, every time you want to run the program, simply double click `run.sh`.

**For Windows:** Double click `run.bat`.

### During Execution

When execution begins, the program will automatically proceed to discovering tour guides and tour
times based on the availability Excel and the `TOUR_DATA` variable, respectively. The program will
then display the number of tour guides and tour times discovered. Ensure this number matches what
you've programmed, then type "yes" and hit enter.

The scheduling program will now run following the prarameters you've set. Please pay attention to
the following possible messages during scheduling:

- `[WARN] X tour time is understaffed` --> The number of guides could not be assigned such that the
established maximum group size was reached. The true expected group size will be displayed.
- `[WARN] Unable to assign X at round Y and following` --> The tour guide listed could not be
scheduled for a tour time after a particular round because no viable candidates remained.
This situation occurs because the remaining availabile tour times were on a previously assigned
time's exclude list or there are no remaining times that work with the guide's schedule.
- `[INFO] X tour time is overstaffed` --> This message is advisory. It simply means that after
scheduling, there were gtour times at which too many guides were assigned such that the expected
group size got below the minimum. The expected group size will be displayed after the message.

Next, the program will ask you if you'd like to display the tour times in the console. This step is
not required, but it may be helpful so that you can get a preliminary look at the data before
generating an Excel file. Then, the prompt for the Excel file will appear after the tour times list
(if you opted in). Responding yes will create the Excel file in the selected directory.

Before proceeding to the email step, it is **imperative** that you review the data to avoid
accidental emails containing erronious information. You can review either the Excel file or the
console output. Both sources should contain identical data. Also, you **must open the Outlook app**
and sign in using the email you'd like to send the emails from before proceeding.

Email messages come in two forms and can be delivered in two different ways. Form 1: Send an
email to all guides which contains their tour times, or form 2: send an email to each tour time
with all guides' emails in the "to" address block. If more than one time is assigned per guide
(`TARGET_NUM_TIMES > 1`), the program will automatically select form 2. Delivery type 1 is to
show messages onscreen in Outlook. Delivery type 2 sends all messages automatically. Note that the
use of the "send all" option is discouraged unless the volume of messages is quite large.

Once the emails have been displayed, the process will terminate.

## Features in Progress

This project will add several functions to users who are not as adept with changing Python code
directly. GUI developments are ongoing.

- [ ] Add ability to create tour time dictionary using Slate/Excel/GUI
- [ ] Sample availability form and output in an examples folder
- [ ] Proper logging semantics
- [ ] Support for co-lead statistics to ensure proper staffing for training
- [ ] Modification for guide training scheduling
- [x] Extract customizable fields into a single folder for unified access
- [x] Email capabilities to send out mass emails when groups are assigned
- [x] GUI in main file to allow customization at user runtime
