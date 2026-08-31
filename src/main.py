# Author: Jared Contant
# Since: 2026-05-07
# Description: Contains simple UI helper methods and runs the schedule program.

from tour_time import get_tour_times, TourTime
from tour_guide import TourGuide
from data_utility import get_tour_guides, generate_out_excel
from mail_service import EmailBatch
from schedule import Schedule

from settings import TARGET_NUM_TIMES, MAIN_DATA_PATH
from settings import ENABLE_SATURDAY, SATURDAY_DATA_PATH


# ---------------------------------FUNCTION SECTION---------------------------------
def get_yes_no_response(message: str) -> bool:
    """Gets a yes or no response to a question from the console. Will accept "y" or "n" in any
    case with any following letters. Will re-prompt the user until they enter a valid string.

    Args:
        message (str): The question to display to the user.

    Returns:
        bool: True if the user responded yes, False if they responded no.
    """
    raw = input(message).strip().lower()
    
    while not (raw[0:1] == "y" or raw[0:1] == "n"):
        print("Invalid response. Please respond with yes or no.")
        raw = input(message).strip().lower()
    
    return raw[0:1] == "y"


def get_option_list(options: list[str]) -> int:
    """Asks for the user to choose options from a list in the console, then returns the index of
    the option the user picked. Will prompt the user until a valid input is selected.

    Args:
        options (list[str]): The list of options to display to the user.

    Returns:
        int: The index of the option that the user selected.
    """
    print("Options:")
    for i in range(len(options)):
        print(f"{i + 1}: {options[i]}")
    
    raw = input(f"Please select an option (1 - {len(options)}): ")
    raw = raw.strip()
    
    while not (raw.isdigit() and int(raw) <= len(options) and int(raw) > 0):
        print("Please select an integer option only in the given range!")
        raw = input(f"Please select an option (1 - {len(options)}): ")
        raw = raw.strip()
    
    return int(raw) - 1


def run_modify_dialog(guides: list[TourGuide], times: list[TourTime], saturday_times: list[TourTime]):
    done = False
    mod_options = ["Move guide (weekday only)", "Add guide", "Remove guide", "Exit modify dialog"]
    all_times = times + saturday_times
    
    while not done:
        name_raw = str(input("Enter the name of the tour guide to swap (First Last): ")).strip()
        guide: TourGuide | None = None
        
        for g in guides:
            if name_raw == g.name:
                guide = g
        
        if guide is None:
            # We couldn't find the tour guide to swap!
            print(f"We couldn't match {name_raw} to a guide in our records. Please try again.")
            continue
        
        # Print out all the information we have about this guide.
        print(f"Successfully located {guide.name}!\nAvailability: {guide.availabile_times};\
 Assignments: {guide.assigned_times}")
        if ENABLE_SATURDAY:
            print(f"Saturday non-available: {guide.non_avail_saturdays};\
 Saturday assignments: {guide.assigned_saturdays}")
        print()
        
        modif_choice = get_option_list(mod_options)
        if modif_choice == 0:
            if TARGET_NUM_TIMES > 1:
                print("Sorry! This option is only available for weekday times. Please use the less\
 restrictive options instead.\n")
                continue
            elif guide.is_unassigned():
                print("[WARN] This guide is unassigned. Cannot move this guide.")
                continue
            
            time = user_select_tour_time(f"Please enter the time you wish to move {guide.name} to: ", times)
            times[guide.assigned_ids[0]].move_guide(guide, time)
            # Re-display times
            for time in times:
                print(str(time) + "\n")
            if ENABLE_SATURDAY:
                print("\nSaturday times:\n")
                for time in saturday_times:
                    print(str(time) + "\n")
            print("[INFO] Success!")
            
        elif modif_choice == 1:
            time = user_select_tour_time(f"Please select the tour time to add {guide.name} to: ", all_times)
            add = time.assign_guide(guide)
            if not add:
                print(f"[WARN] Addition not completed due to guide already assigned.")
            else:
                # Re-display times
                for time in times:
                    print(str(time) + "\n")
                if ENABLE_SATURDAY:
                    print("\nSaturday times:\n")
                    for time in saturday_times:
                        print(str(time) + "\n")
                print("[INFO] Success!")
            
        elif modif_choice == 2:
            time = user_select_tour_time(f"Please select the tour time to remove {guide.name} from: ", all_times)
            rem = time.remove_guide(guide)
            if rem is None:
                print(f"[WARN] {guide.name} was not removed from {time.get_time_date()} because\
 they were not assigned to that time.")
            else:
                # Re-display times
                for time in times:
                    print("\n\n" + str(time) + "\n")
                if ENABLE_SATURDAY:
                    print("\nSaturday times:\n")
                    for time in saturday_times:
                        print(str(time) + "\n")
                print("[INFO] Success!")
                
        else:
            break
        
        done = not get_yes_no_response("Would you like to make another modification? (y/n): ")     


def user_select_tour_time(prompt: str, times: list[TourTime]) -> TourTime:
    """A function that allows the user to select a tour time using a given prompt. Will re-prompt
    the user until a TourTime object can be located in the passed times list.

    Args:
        prompt (str): The prompt to send to the user when asking for the tour time.
        times (list[TourTime]): The list of tour times in which to search for the user's desired 
        time.

    Returns:
        TourTime: The TourTime object that the user selects.
    """
    time: TourTime | None = None
    
    while time is None:
        sel_raw = str(input(prompt)).strip()
        
        for t in times:
            # If the time and date match that's fine, but it's also fine for just the time to match 
            # if this is a weekday time
            if t.get_time_date() == sel_raw or (t.time == sel_raw and t.date is None):
                time = t
                break
        
        if time is None:
            print("No tour time found. Please ensure the time is entered exactly as written in\
 settings.py. If the tour is a Saturday or non-weekly tour time, the date must be listed in\
 parentheses in MM/DD/YYYY format.\n")
    
    return time
                

# -------------------------------END FUNCTION SECTION-------------------------------
input("[EULA] By using this software, you agree to the user license agreement found in README.md.\
 All use of this software is subject to that agreement. By pressing enter to continue to the\
 program, you agree to the license:")

print("\n\nWelcome to the tour guide scheduler! Now proceeding to data gathering...")
print("[INFO] Getting tour guides and times data...")

guides = get_tour_guides()
times = get_tour_times()
saturday_times: list[TourTime] = []

if ENABLE_SATURDAY:
    saturday_times = get_tour_times(True)
    print(f"[INFO] Discovered {len(guides)} tour guides, {len(times)} weekday tour times, and\
 {len(saturday_times)} Saturday tour times.")
else: 
    print(f"[INFO] Discovered {len(guides)} tour guides and {len(times)} tour times!")
print("Please verify that all of the above information is correct and matches your records.\n")

goto_schedule = get_yes_no_response("Are you sure you'd like to proceed to scheduling? (y/n): ")

if not goto_schedule:
    print("[INFO] Scheduling aborted. Goodbye!")
    exit(0)

sch = Schedule(guides, times, saturday_times)
sch.run()
print("\n")

include_preview = get_yes_no_response(
    "Would you like to preview all tour times in console? (y/n): ")

if include_preview:
    for time in times:
        print(str(time) + "\n")
    if ENABLE_SATURDAY:
        print("\nSaturday times:\n")
        for time in saturday_times:
            print(str(time) + "\n")
    
    if get_yes_no_response("\nWould you like to perform manual tour guide modifications (y/n): "):
        run_modify_dialog(guides, times, saturday_times)
    
goto_excel = get_yes_no_response("\nDo you want to continue to Excel generation? (y/n): ")

if not goto_excel:
    print("\nGoodbye!")
    print("[INFO] Session terminated")
    exit(0)

print("\n")
generate_out_excel(times, MAIN_DATA_PATH)

if ENABLE_SATURDAY:
    print("[INFO] Proceeding to Saturday excel generation...")
    generate_out_excel(saturday_times, SATURDAY_DATA_PATH)

print("\nPlease verify the correctness of the tour times before proceeding to email generation.")
goto_email = get_yes_no_response("\nWould you like to proceed to email generation? (y/n): ")

if not goto_email:
    print("\nGoodbye!")
    print("[INFO] Session terminated")
    exit(0)
    
email_type = 0

if TARGET_NUM_TIMES > 1:
    print("\n[INFO] Email format autoselect: All guides receive an email\n")
elif not ENABLE_SATURDAY:
    email_type = get_option_list(["All guides receive an email", "All tour times receive an email"])
else:
    # For Saturdays, special email options are available.
    email_type = get_option_list(
        ["All tour times get an email, but Saturday assignments are sent out individually",
        "All tour times get an email, including Saturdays (2 emails per guide)", 
        "All tour guides get an email with Saturdays included in their personal list."]
        ) + 2

send_warnings = get_yes_no_response("\nWould you like to send a warning message to guides with\
 scheduling problems? (y/n): ")

print("\n[INFO] Generating emails...")
if send_warnings:
    batch = EmailBatch(times, guides, email_type, saturday_times, 
                       sch.get_balked_assign(), sch.get_balked_assign_saturday())
else:
    batch = EmailBatch(times, guides, email_type, saturday_times)
print("[INFO] Emails generated!\n")

email_delivery = get_option_list(["Show emails in Outlook", "Send emails automatically"])

print("\n[INFO] Proceeding to email delivery...")
if email_delivery == 0:
    batch.show_all()
else:
    confirm_send = get_yes_no_response("Please confirm you'd like to send all emails immediately \
(y/n): ")
    if confirm_send:
        batch.send_all()
        print("[INFO] Email delivery complete! Goodbye!\n")
    else:
        print("[INFO] Email delivery aborted. Goodbye!\n")
