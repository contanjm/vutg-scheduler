# vutg-scheduler

A scheduling algorithm to automatically place tour guides at the proper tour time throughout a
given period of time in the year. More information to come in this file as the code and
implementation details are fleshed out.

Supported OS: Mac is fully supported. Other OS types are supported, but the email client is not
available for non-mac users.

This document is primarily for Vanderbilt Tour Guides C-Team, and should be used as a reference
for explaining how the scheduler works and setting it up. It can also be used for troubleshooting
if behavior is not working as expected. For any additional questions, please contact Jared Contant
at [jared.m.contant@gmail.com].

Modification outside of `settings.py`, including the addition of new features, may have unintended consequences (in addition to being prohibited by the license agreement below). Please consult Jared
before making any substantive changes to this or any other document in the project.

## Credits, License, and Limited Release

Copyright © 2026 Jared Contant. All rights reserved.

Permission is granted to officers of Vanderbilt Tour Guides and employees of the Vanderbilt Office
of Undergraduate Admissions to use this software for official university purposes. No other license
is granted.

Modification of the source code, except for routine configuration through `settings.py`, requires
the prior written permission of the author.

This software is provided "as is" without warranty of any kind. The author shall not be liable for
any damages arising from its use.

All rights, title, and interest in the software remain with the author.

## The Algorithms

**The main scheduling algorithm** is centered around providing the maximum number of
tour guides in a "greedy" approach, meaning that once a guide is assigned, they remain assigned to
that tour time. Once the algorithm begins, all tour guides are placed in a priority queue sorted by
number of tour times available. The guide pulled from the queue will always have the least number of
times marked as available. The system then looks at their available tour times and assigns them to
the tour time that has the highest "capacity score", which is defined as the number of visitors per
group divided by the maximum number of visitors per group, or
`max_visitors / num_guides_assigned / MAX_GROUP_SIZE`. The algorithm thus prioritizes both
guides with less availability and tour times that are in need of staffing. This assignment process
continues the number of times each guide is expected to give a tour (controlled by
`TARGET_NUM_TIMES`). Once scheduling is complete, the program will display the tours that are
over- or understaffed based on the criteria set in `settings.py` (see [scheduling parameters](#part-2-scheduling-parameters) for more information). If a guide cannot be assigned during a round, the program prints a warning, marks that guide as unable to receive further assignments, and
continues scheduling the remaining guides. *This algorithm prioritizes the least available guides*
*and then the tour times that are farthest away from their capacity limits.*

**The Saturday scheduling algorithm** is altogether separate from the main algorithm because it
accesses different parts of the Tour Guide dataset, employing a ranking system and negative
availability—users mark when they are NOT available. In this algorithm, guides are processed in a
queue, similar to the main algorithm, except that the queue prioritizes guides who have the most
Saturdays marked as *un*available. Then, for each guide, we select from among the tour times that
are allowed for assignment (no excluded ids already assigned and not already assigned there) and
that are understaffed (need additional guides to get below the maximum allowable group size). Among
the understaffed, allowed tour times, our guide selects the time ranked highest on their list. If
a guide has not indicated that any Saturday tour time is available, the guide will balk and a
warning message will be printed. *This algorithm prioritizes the least available guides, then*
*understaffed tour times, then the guide's rank of available dates.*

**The Saturday staffing rectification algorithm** runs if you don't want to allow understaffed Saturdays, even if guides are forced to give more than one Saturday tour. You can enable this
behavior via `ALLOW_UNDERSTAFFED_SATURDAYS` in `settings.py`. To find more guides to assign, we look at each understaffed tour time in turn. For each tour time, we select among tour guides that are allowed to be assigned to this tour time. We first find guides with the minimum number of Saturday times assigned, then if that number is equal, we look for the guide who ranked this tour time
highest. This prevents a guide from receiving an additional Saturday when another eligible guide has fewer Saturday assignments. Preference ranking is used only to choose among equally burdened
eligible guides. The search for tour guides continues until the time is properly staffed, or no more tour guides can be assigned to this tour time. *This algorithm prioritizes equal staffing levels,*
*then guides' Saturday ranks.*

## Download Instructions

1. Download the vutg-scheduler folder via git pull or ssh.

2. Create directories: out, data.

3. **Copy** `examples/settings.py` into the `src` folder

*Note: Ensure the files are located on your local machine, not in a OneDrive folder.*

## Setup Instructions

### Part 1: Availability Form

1. Create a Google/Microsoft form. Ensure the "collect email" and "limit to one response" options
are enabled. Duplicate responses WILL create errors in scheduling.

2. Ensure the following fields are included in the form:

    - Full name
        - **NOTE:** You should consider changing these names to match each guide's preferred name
        (if different from the automatically-provided name)
    - Availability (with a dropdown menu). Users should not be able to type in availability. Match
    must be exact.
        - **NOTE:** You should include the start times for all available tour times, even
        if they are close together and spaced out over several weeks. You should not include
        duplicate entries for tour times that take place across several weeks with the same start
        time.

3. If you plan on scheduling Saturdays as well, ensure the following fields are also present:
    - Unavailable saturdays.
        - **NOTE:** Do not include a "none of the above" option.
    - Saturday rank (ensure this is a required question, and that all Saturdays are listed and
    exactly match the fields in the unavailable saturdays checkbox list)

4. Make sure the availability is listed with a day of the week and time. Take note of the different
options and ensure there are no trailing spaces. It will be important to copy the names exactly.
The format should be something like `Monday 9:30am` or `Saturday 10:45am`. These must exactly match
the times found in the `TOUR_DATA` list (see [tour time data](#part-5-tour-time-data)).

5. You should add a "None of these times work" option to the weekday schedule. Take special note
of the exact wording used as it will be important for the
[excel parameters](#part-3-excel-parameters) section.

### Part 2: Scheduling Parameters

Scheduling parameters are set in `src/settings.py`. Each field in the file has a description with a
comment (denoted by a '#' at the beginning of the line). More detailed descriptions can be found
below.

1. **TARGET_NUM_TIMES:** Holds the number of tour times to assign to each guide during scheduling.
For weekly tour times, this should always be set to 1. If the number is >1, there may be cases
where a tour guide is not assigned to the required number of tour times. In these cases, the
program will notify the user that that guide could not be assigned. See [Run Instructions](#run-instructions) for more information. A guide not being assigned to the required number of
times is referred to as "balking" throughout the document. Also note that `ENABLE_SATURDAY` should
**NOT** be enabled if `TARGET_NUM_TIMES > 1` because all Saturdays will be treated as individual
dates for the purposes of scheduling when individual dates are assigned. When scheduling individual dates `TARGET_NUM_TIMES > 1`, multiple tour times may share the same time value but have different
date values. The time field must continue to match the recurring availability option on the availability form exactly; only the date field should differ between occurrences.

2. **MAX_GROUP_SIZE:** Holds the maximum tour group size that any tour guide should be allowed to
have. This variable determines how high of a priority each tour time is given as guides are
distributed. The capacity scores are calculated via the following equation: `max_visitors / num_guides_assigned / MAX_GROUP_SIZE` If this parameter is not met for all tour times, the log
will alert the user during scheduling. Also determines adequate staffing levels for Saturday tours.

3. **MIN_GROUP_SIZE:** Determines the threshold at which to alert the user that one or more tour
time(s) has received so many guides as to make the maximum group size very small. This field is
advisory only, and does not affect how the program assigns guides.

4. **ENABLE_SATURDAY:** Allows the Saturday scheduling algorithm to run separately from the weekday
program. If this flag is set to True, the form items in [Part 1](#part-1-availability-form) related
to Saturdays are required. Also, several other items throughout this document become required or
altered. Please see [Program Execution](#executing-the-program) for algorithmic differences when scheduling Saturdays.

5. **ALLOW_UNDERSTAFFED_SATURDAYS:** If set to `False`, forces all Saturday tour times to have an
adequate staffing level. Will assign additional Saturday tour times to guides based on the
[Saturday Scheduling Algorithm](#the-algorithms). If set to `True`, will only assign one Saturday
time per guide and send a warning about understaffed times.

### Part 3: Excel Parameters

Program parameters are set in `src.settings.py`. Each field in the file has a description with a
comment (denoted by a '#' at the font of the line). More detailed descriptions can be found below.

1. **AVAIL_FORM_PATH:** The path to the availability form. Paths can be relative to the root folder
of the project (where this document is located) or absolute. For clarity, I'd recommend placing
the availability form in a directory, usually called `data` by convention. Then, your path might
look something like `data/availability.xlsx`.

2. **AVAIL_SPLIT_CHAR:** The character used to split different responses under the availability
dropdown question. For Microsoft Forms, that character is usually ";", but this could depend on
your settings and the software you use. This must be set correctly for tour guide availability to
properly populate.

3. **NO_AVAIL_STRING:** The string which users select when they are not able to make any weekday
tour times. It should look something like "None of these times work for me". This will suppress
warnings from the Excel extractor when it doesn't recognize this as a valid tour time.

4. **EMAIL_COL:** The column (one-based) where tour guide emails are located. You should always opt
for the automatic collection column if available to avoid user errors and possible trailing spaces.
When in doubt, the automatic collection column is the leftmost (lowest index) column where emails
are located.

5. **NAME_COL:** The column (one-based) where the names of tour guides are located. Again, it is
recommended to use the automatic collection column for names when available.

6. **AVAIL_COL:** The column where tour guide availability is located. All availability for one
guide must be located in one cell and be separated by the `AVAIL_SPLIT_CHAR`.

7. **OUT_DATA_PATH:** The path at which to save the final schedule (in Excel format). Like the
availability form, the convention is to place this file in a directory called `out`. This would
make the final path look something like `out/schedule.xlsx`.

8. **SATURDAY_UNAVAIL_COL:** The column (one-based) where guides mark which Saturdays are not
available. (Required only if Saturday scheduling is enabled)

9. **SATURDAY_RANK_COL:** The column (one-based) where guide ranking of Saturdays is displayed.
Should always be listed with highest preference first, lowest preference last. All times *must* be
ranked, even if the guide is unavailable at one particular time. (Required only if Saturday
scheduling is enabled)

10. **SATURDAY_DATA_PATH:** The path at which to save the Saturday schedule (in Excel format).
Like the availability form, the convention is to place this file in a directory called `out`. This
choice would make the final path look something like `out/sat_schedule.xlsx`. (Required only if Saturday scheduling is enabled)

### Part 4: Email Data

Program parameters are set in `src.settings.py`. Each field in the file has a description with a
comment (denoted by a '#' at the font of the line). More detailed descriptions can be found below.
Email data is split into the parameters used for "to all guides" emails and "to all tour times"
emails. Usage will depend on the selected email mode during run (see [Run Instructions](#run-instructions)).

**NOTE:** It is a good idea to fill out all of the fields with the most current information, but
which of the following fields is used will depend on the delivery type you select for emails.

1. **TO_TIME_SUBJECT:** The email subject for "to all tour times" emails. Used for delivery types
2, 3, and 4.

2. **SATURDAY_SUBJECT:** The email subject for Saturday tour time emails when the entire tour time
is sent one mass email. Used for delivery types 3 and 4.

3. `get_to_time_body(time_text: str)`: Returns the message body for "to all tour times" emails.
Note that HTML interpretation is used when creating the message. You can use \<b> for bold, \<br>
to return a line, \<i> for italics, and so on. You can get more information about HTML formatting
codes by looking at `example/settings.py`, or at [this website](https://www.w3schools.com/html/html_formatting.asp) In order to place the information about the tour time in the email, you must
end the quote, add the time_text, then add the remaining text in quotes. An example of including
the text would be: `"Your tour is: " + time_text + "! More info..."`. Again, see the example
settings file for more information. Used for delivery types 2 and 3.

4. `get_to_saturday_time_body(time_text: str)`: Returns the message body for all emails sent to
to an entire Saturday tour time (sent to all assigned guides in one email). The same rules about
HTML formatting apply (see #3 above). Used for delivery type 4.

5. **CC_FIELD_EMAILS:** The emails to cc on all "to all tour times" emails. Should include you and
other exec members who this pertains to (c-team). Used for delivery types 2, 3, and 4.

6. **TO_GUIDE_SUBJECT:** The email subject for "to all tour guides" emails. Used for delivery types
1 and 5.

7. **BALK_SUBJECT:** The emails subject for all guides who were not scheduled properly (if this
option is selected during execution).

8. `get_to_guide_body(guide_name: str, times: str)`: Returns the message body for "to all tour
guides" emails. The same rules about HTML formatting apply (see #3 above). The guide name is just
the guide's full name as entered. The times variable is just a list of all their assigned tour
times separated by commas. Used for delivery types 1 and 5.

9. `get_to_guide_saturday_only_body(guide_name: str, time: str)`: Returns the message body for
the email sent to all tour guides with only their assigned Saturday times. Expects that the regular
tour times will be sent in a separate email. Used for delivery type 3.

10. `get_to_guide_balked_assign(issue_weekday: bool, issue_saturday: bool)`: Returns the message
body for a guide who was not assigned to required tour times. The message varies slightly based on
the passed parameters, indicating whether the guide had an issue with weekday or Saturday tour times
(or both).

### Part 5: Tour Time Data

The list of dictionaries called `TOUR_DATA` at the end of `settings.py` holds critical information
about each tour time which is used for scheduling. `TOUR_DATA` is a list of dictionaries, each of
which holds a consistent format which is interpreted as the program runs. See `example/settings.py`
for an example of how it should look. For more information about Python dictionaries, visit
[this link](https://www.w3schools.com/python/python_dictionaries.asp).

Tour times can either be weekly or one-time occurrences. If a tour time is weekly, the date field
should be set to `None`. If non-weekly times are used, each occurrence of a tour time must be
included.

Required fields for the dictionary:

1. `"id" : int` Holds the sequential id number of this tour time. Must be unique.

2. `"time" : str` Holds the day of the week and time this tour takes place. Must **EXACTLY** match
the times listed in the [availability form](#part-1-availability-form).

3. `"date" : str | None` Holds the date when this tour time will take place. Should be set to
`None` if the tour time is weekly. Should be in MM/DD/YYYY format.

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

If `ENABLE_SATURDAY` is set to True, you must complete the `TOUR_DATA_SATURDAY` dictionary in the
same manner. If `ENABLE_SATURDAY` is set to False, you can just let this dictionary equal None.
Please also note the changes to the Saturday dictionary:

- The id numbers do not have to be unique to the other tour times (i.e. you may start at 0 again)

- The "date" attribute should not be set equal to None.

- The names should include a time and a date in some form in addition to the date attribute.

## Run Instructions

### External Dependencies

You must download the latest version of Python to run this program. You can find download
instructions for your operating system on [the Python website](https://www.python.org/downloads/).
Follow the installation instructions until the process is complete. Use default options when
available.

You must then install several libraries to ensure the program can run properly. First, check if
pip (the Python install client) is downloaded. Open Command Prompt on Windows or Terminal on Mac.
Type `pip --version`, then press enter. You should see the version pop up. If not, you'll need to
install pip separately. You can do that by following the
[pip install instructions](https://pip.pypa.io/en/stable/installation/).

Then, run the following command to install all the dependencies for this program:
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
then display the number of tour guides and tour times discovered. If Saturday scheduling is enabled,
the number of Saturday tours will also be displayed, confirming data from `TOUR_DATA_SATURDAY`.
Ensure this number matches what you've programmed, then type "yes" and hit enter.

The scheduling program will now run following the parameters you've set. Please pay attention to
the following possible messages during scheduling:

- `[WARN] Y is understaffed` --> The number of guides could not be assigned such that the
established maximum group size was reached for tour time Y. The true expected group size will be displayed.
- `[WARN] Unable to assign X at round Z and following` --> Tour guide X could not be
scheduled for a tour time after round Z because no viable candidates remained.
This situation occurs because the remaining available tour times were on a previously assigned
time's exclude list or there are no remaining times that work with the guide's schedule.
- `[INFO] Y is overstaffed` --> This message is advisory. It simply means that after
scheduling, there were tour times at which too many guides were assigned such that the expected
group size got below the minimum for tour time Y. The expected group size will be displayed after
the message.

Next, if the `ENABLE_SATURDAY` flag is enabled, the program will proceed to schedule Saturday times.
Please note the following messages you may receive during scheduling:

- `[WARN] Unable to assign X to a Saturday tour due to no allowed Saturdays marked available.` --> Guide X marked all Saturdays unavailable, or there are no allowed assignments remaining (via prohibited id numbers), so we can't assign them to a time.
- `[WARN] Y is understaffed` --> The number of guides could not be assigned such that the
established maximum group size was reached for tour time Y. The true expected group size will be displayed.
- `[INFO] Y is overstaffed` --> This message is advisory. It simply means that after
scheduling, there were tour times at which too many guides were assigned such that the expected
group size got below the minimum for tour time Y. The expected group size will be displayed after
the message.

Then, if `ALLOW_UNDERSTAFFED_SATURDAYS` is set to False, the following error messages may appear
if tours are understaffed after one round of assignment:

- `[WARN] X did not rank Y. Ignoring this guide for assignment to this time.` --> Guide X did not
rank time Y in their ranking. This should never occur if the form is properly formatted to ensure
all guides rank all Saturday times, regardless of availability.
- `[WARN] Cannot assign sufficient guides to Y due to no available guides` --> We attempted to add
guides to tour time Y, but all of the candidates for assignment were not available at this time.

Next, the program will ask you if you'd like to display the tour times in the console. This step is
not required, but it may be helpful so that you can get a preliminary look at the data before
generating an Excel file. If you need to make manual adjustments, you may only do so if you display the tour time information in the console.

Then, a prompt will ask if you wish to make **manual modifications** to the tour times. If you
respond yes, you can pick from a variety of options. When selecting a guide, enter the name in
`First Last` format, matching the original Excel sheet. Then, when entering tour times, you must
include the tour time as written, unless you're entering a weekly tour time whose "date" attribute
is set to `None` in `settings.py`. **WARNING:** Manual modifications override the protections on
assigning guides to tour times they're not supposed to be in. Please be cautious to ensure no
modification results in an impossible/undesired outcome.

Next, the prompt for the Excel file will appear after the tour times list
(if you opted in). Responding yes will create the Excel file in the selected directory. It will
also create the Saturday Excel file at the specified path if `ENABLE_SATURDAY` is set to true.

Before proceeding to the email step, it is **imperative** that you review the data to avoid
accidental emails containing erroneous information. You can review either the Excel file or the
console output. Both sources should contain identical data. Also, you **must open the Outlook app**
and sign in using the email you'd like to send the emails from before proceeding.

Email batches can be delivered using one of five delivery types, each varying slightly in behavior.
Please see [Email Setup](#part-4-email-data) for information about which information will be used
depending on the delivery type.

1. Send an email to all guides which contains their individual tour times
2. Send an email to each tour time with all guides' emails in the "to" address block. If more than
one time is assigned per guide (`TARGET_NUM_TIMES > 1`), the program will automatically select
type 2.
3. (Saturday only) An email is sent to each weekday tour time, but individual emails are sent to
each guide with their Saturday tour time separately.
4. (Saturday only) All tour times get an email, including Saturday tour times. In this mode, the
number of emails received matches the number of tour times each guide has.
5. (Saturday only) One email is sent to each guide containing both their weekday and Saturday tours.

Then, the program will ask you if you want to send an email to guides with scheduling problems. If
you enable this behavior, all guides who did not receive the proper number of weekday or Saturday
tour assignments will receive an additional email warning them that they were not scheduled
properly and to contact C-Team to discuss conflicts. This message is adjustible by means of
`BALK_SUBJECT` and `get_to_guide_balked_assign()` in `settings.py`.

Next, select an option for what to do with the generated emails. Option 1 displays all emails in Outlook so that you can preview before sending and option 2 sends all emails immediately without
the option to preview. If you send the emails immediately, the error messages will come after all
regular tour time emails are sent.

Once the emails have been displayed or sent, the process will terminate.

## Features in Progress

This project will add several functions to users who are not as adept with changing Python code
directly. GUI developments are ongoing.

- [ ] Add ability to create tour time dictionary using Slate/Excel/GUI
- [ ] Add location data for Saturday tours
- [x] Send balked guides a warning email
- [ ] Sample availability form and output in an examples folder
- [ ] Proper logging semantics
- [ ] Support for co-lead statistics to ensure proper staffing for training
- [ ] Modification for guide training scheduling
- [x] Extract customizable fields into a single folder for unified access
- [x] Email capabilities to send out mass emails when groups are assigned
- [x] GUI in main file to allow customization at user runtime
