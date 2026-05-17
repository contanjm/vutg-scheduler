# Author: Jared Contant
# Since: 2026-05-07
# Description: Contains the data about each tour time needed to accomplish scheduling.


from tour_guide import TourGuide, GuideQueue
from tour_time import TourTime, get_tour_times
from data_utility import get_tour_guides, generate_out_excel
from mail_service import EmailBatch

from settings import TARGET_NUM_TIMES, MAX_GROUP_SIZE, MIN_GROUP_SIZE

# ---------------------------------FUNCTION SECTION---------------------------------

class Schedule:
    """A class that represents one generated schedule given the input tour guides, tour times, and 
    set parameters.
    """
    
    def __init__(self, min_group_size: int, max_group_size: int, target_num_times: int, 
                 guides: list[TourGuide], times: list[TourTime]) -> None:
        self.__min_group_size = float(min_group_size)
        self.__max_group_size = float(max_group_size)
        self.__target_num_times = target_num_times
        self.__guides = guides
        self.__balk_assign = []
        self.__times = times
        self.__done = False
        self.__understaffed_times = []
        self.__overstaffed_times = []
        
        if self.__min_group_size > self.__max_group_size:
            raise ValueError("Cannot set minimum group size greater than maximum group size.")
    
    
    def get(self) -> list[TourTime]:
        if not self.__done: return []
        return self.__times
    
    
    def __get_highest_score(self, candidates: list[TourTime]) -> TourTime:
        high_score = candidates[0].get_capacity_score()
        hs_candidate = candidates[0]
        
        for candidate in candidates:
            if candidate.get_capacity_score() > high_score:
                high_score = candidate.get_capacity_score()
                hs_candidate = candidate
        
        return hs_candidate
    
    
    def run(self) -> None:
        print("[INFO] Scheduling process started...")
        queue = GuideQueue(self.__guides)
        for round in range(self.__target_num_times):
            print(f"[INFO] Beginning assignment round {round}...")
            # New round of assigning guides to tour times
            queue.reset()
            
            while not queue.is_empty():
                # Our goal is now to assign this guide to a tour time for which they are 
                # available.
                guide = queue.pop()
                candidates: list[TourTime] = []
                
                if guide in self.__balk_assign:
                    continue
                
                # Get all the candidates this guide COULD possibly be assigned to 
                # (i.e. is available at this time, does not prevent us from being assigned, and 
                # does not already have us as assigned)
                for tour_time in self.__times:
                    if (guide.is_available(tour_time.time) and 
                        tour_time.is_assignment_allowed(guide) and 
                        not tour_time.has_assigned(guide)):
                        # assignment allowed for this tour time, so keep it around
                        candidates.append(tour_time)
                
                if len(candidates) == 0:
                    print(f"[WARN] Unable to assign {guide.name} at round {round} and " +
                        "following due to no allowed times remaining.")
                    self.__balk_assign.append(guide)
                elif len(candidates) == 1:
                    candidates[0].assign_guide(guide)
                else:
                    # The tricky part: Which candidate needs us most?
                    assigned = False
                    
                    # If the candidate is empty, then add us there. They really need it.
                    for candidate in candidates:
                        if candidate.is_empty():
                            # If the candidate has groups that exceed the max size, then assign us
                            candidate.assign_guide(guide)
                            assigned = True
                            break
                    
                    if not assigned:
                        self.__get_highest_score(candidates).assign_guide(guide)
                        
            print(f"[INFO] Guides assigned for round {round}!")
        print("[INFO] Scheduling completed!")
        print("[INFO] Verifying staffing levels...")
        
        # Gather data to ensure no tours are understaffed or overstaffed
        for tour_time in self.__times:
            if tour_time.get_group_size() > self.__max_group_size:
                self.__understaffed_times.append(tour_time)
                print(f"[WARN] {tour_time.get_time_date()} is understaffed, with group sizes of {tour_time.get_group_size()} possible.")
            if tour_time.get_group_size() < self.__min_group_size:
                self.__overstaffed_times.append(tour_time)
                print(f"[INFO] {tour_time.get_time_date()} is overstaffed, with group sizes of {tour_time.get_group_size()} possible.")
        
        print("[INFO] Done verifying staffing levels!")
        print("[INFO] Checking all guides assigned...")        
        
        if len(self.__balk_assign) != 0:
            print(f"[WARN] {len(self.__balk_assign)} guides could not be assigned due to " +
                "un-assignable tour times. See warnings for more information.")
        else:
            print("[INFO] All guides assigned!")
        
        print("[INFO] Soultion verification complete! Scheduling complete!")

        self.__done = True
    
   
def get_yes_no_response(message: str) -> bool:
    raw = input(message).strip().lower()
    
    while not (raw[0:1] == "y" or raw[0:1] == "n"):
        print("Invalid response. Please respond with yes or no.")
        raw = input(message).strip().lower()
    
    return raw[0:1] == "y"


def get_option_list(options: list[str]) -> int:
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
    
# -------------------------------END FUNCTION SECTION-------------------------------

print("Welcome to the tour guide scheduler! Now proceeding to data gathering...")
print("[INFO] Getting tour guides and times data...")

guides = get_tour_guides()
times = get_tour_times()

print(f"[INFO] Discovered {len(guides)} tour guides and {len(times)} tour times!")
print("Please verify that all of the above information is correct and matches your records.\n")

goto_schedule = get_yes_no_response("Are you sure you'd like to proceed to scheduling? (y/n): ")

if not goto_schedule:
    print("[INFO] Scheduling aborted. Goodbye!")
    exit(0)

sch = Schedule(MIN_GROUP_SIZE, MAX_GROUP_SIZE, TARGET_NUM_TIMES, guides, times)
sch.run()
print("\n")

include_preview = get_yes_no_response(
    "Would you like to preview all tour times in console? (y/n): ")

if include_preview:
    for time in times:
        print(str(time) + "\n")
    
goto_excel = get_yes_no_response("\nDo you want to continue to Excel generation? (y/n): ")

if not goto_excel:
    print("\nGoodbye!")
    print("[INFO] Session terminated")
    exit(0)

print("\n")
generate_out_excel(times)

print("\nPlease verify the correctness of the tour times before proceeding to email generation.")
goto_email = get_yes_no_response("\nWould you like to proceed to email generation? (y/n): ")

if not goto_email:
    print("\nGoodbye!")
    print("[INFO] Session terminated")
    exit(0)
    
email_type = 0

if TARGET_NUM_TIMES > 1:
    print("\n[INFO] Email format autoselect: All guides recieve an email\n")
else:
    email_type = get_option_list(["All guides recieve an email", "All tour times recieve an email"])

print("\n[INFO] Generating emails...")
batch = EmailBatch(times, guides, email_type)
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
