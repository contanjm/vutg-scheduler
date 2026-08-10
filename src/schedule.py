# Author: Jared Contant
# Since: 2026-08-03
# Description: Contains the Schedule class, which represents a full schedule including Saturdays.

from tour_guide import TourGuide, GuideQueue
from tour_time import TourTime
from settings import TARGET_NUM_TIMES, ALLOW_UNDERSTAFFED_SATURDAYS

class Schedule:
    """A class that represents one generated schedule given the input tour guides, tour times, and 
    set parameters.
    """
    
    def __init__(self, guides: list[TourGuide], times: list[TourTime], 
                 saturday_times: list[TourTime] = []) -> None:
        """Creates a Schedule object by initializing all internal fields. Does not run the
        algorithm, instead waiting for the user to call self.run() later on.

        Args:
            guides (list[TourGuide]): The list of TourGuides to schedule.
            times (list[TourTime]): The list of regular times to schedule.
            saturday_times (list[TourTime]): The list of saturday times to schedule. Defaults to [].
        """
        self.__guides = guides
        self.__balk_assign = []
        self.__times = times
        self.__saturday_times = saturday_times
        self.__saturday_map = self._create_time_map(self.__saturday_times)
        self.__done = False
        self.__understaffed_times = []
        self.__overstaffed_times = []
        
        
    def _create_time_map(self, time_list: list[TourTime]) -> dict[str, TourTime]:
        """Creates a hashMap of the times to the corresponding tour time object.
        
        NOTE: Should not be used with regular (non-saturday) times because multiple TourTimes may
        share the same "time" field.

        Args:
            time_list (list[TourTime]): The list of tour times for which to generate the map.

        Raises:
            RuntimeError: If a duplicate time variable is detected.

        Returns:
            dict[str, TourTime]: A map of all time variables to the corresponding TourTime object
            in time_list.
        """
        mp = {}
        
        for time in time_list:
            if time.time in mp:
                raise RuntimeError(f"[ERROR] Cannot include Saturdays with duplicate names.\
 Detected duplicate: {time.time}")
            mp[time.time] = time
        
        return mp
    
    
    def get(self) -> list[TourTime]:
        """Gets the list of regular (non-Saturday) TourTime objects.

        Returns:
            list[TourTime]: The list of non-Saturday TourTime objects this object has been asked
            to schedule.
        """
        if not self.__done: return []
        return self.__times
    
    
    def __get_highest_score(self, candidates: list[TourTime]) -> TourTime:
        """Gets the highest capacity score among a list of TourTimes to assist with scheduling.
        Recall that the highest score is the TourTime which is farthest away from reaching its
        capacity limit.

        Args:
            candidates (list[TourTime]): The list of TourTimes over which to search for the max
            capacity.

        Returns:
            TourTime: The TourTime object with the highest capacity score among the list.
        """
        high_score = candidates[0].get_capacity_score()
        hs_candidate = candidates[0]
        
        for candidate in candidates:
            if candidate.get_capacity_score() > high_score:
                high_score = candidate.get_capacity_score()
                hs_candidate = candidate
        
        return hs_candidate
    
    
    def run(self) -> None:
        """Runs the main scheduling algorithm for weekdays, updating the console with progress.
        Also calls self.__run_saturday() if Saturday scheduling is enabled.
        """
        print("[INFO] Scheduling process started...")
        queue = GuideQueue(self.__guides)
        for round in range(TARGET_NUM_TIMES):
            print(f"[INFO] Beginning assignment round {round + 1}...")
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
                    print(f"[WARN] Unable to assign {guide.name} at round {round + 1} and " +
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
                            candidate.assign_guide(guide)
                            assigned = True
                            break
                    
                    if not assigned:
                        # If none of the candidates was empty, then decide which time needs us most
                        self.__get_highest_score(candidates).assign_guide(guide)
                        
            print(f"[INFO] Guides assigned for round {round + 1}!")
        print("[INFO] Time assignment completed!")
        print("[INFO] Verifying staffing levels...")
        
        # Gather data to ensure no tours are understaffed or overstaffed
        for tour_time in self.__times:
            if tour_time.is_understaffed():
                self.__understaffed_times.append(tour_time)
                print(f"[WARN] {tour_time.get_time_date()} is understaffed, with group sizes of {tour_time.get_group_size()} possible.")
            if tour_time.is_overstaffed():
                self.__overstaffed_times.append(tour_time)
                print(f"[INFO] {tour_time.get_time_date()} is overstaffed, with group sizes of {tour_time.get_group_size()} possible.")
        
        print("[INFO] Done verifying staffing levels!")
        print("[INFO] Checking all guides assigned...")        
        
        if len(self.__balk_assign) != 0:
            print(f"[WARN] {len(self.__balk_assign)} guides could not be assigned due to " +
                "un-assignable tour times. See warnings for more information.")
        else:
            print("[INFO] All guides assigned!")
        
        print("[INFO] Solution verification complete!")
        
        if self.__saturday_times != []:
            self.__run_saturday()
        
        print("[INFO] Scheduling complete!")
        self.__done = True
    
    
    def __run_saturday(self):
        """Runs the Saturday scheduling algorithm, updating the console periodically with progress.
        """
        print("\n[INFO] Saturday scheduling started...")
        balked: list[TourGuide] = []
        direct: list[TourGuide] = []
        unable: list[TourGuide] = []
        for guide in self.__guides:
            assigned = False
            
            for time in guide.saturday_rank:
                # Try to assign each guide to their top preference, then move down the list if the
                # times are overstaffed
                candidate = self.__saturday_map[time]
                if not candidate.is_assignment_allowed(guide):
                    # If we're on the Saturday exclude list, then skip
                    continue
                if candidate.is_understaffed():
                    # If the time is understaffed, then assign and move on
                    candidate.assign_guide(guide)
                    assigned = True
                    break
            
            if not assigned:
                balked.append(guide)
            
        if len(balked) > 0:
            print(f"[INFO] {len(balked)} guides could not be assigned to a Saturday on the first \
round. Reassigning...")
            for guide in balked:
                assigned = False
                for time in guide.saturday_rank:
                    candidate = self.__saturday_map[time]
                    if not candidate.is_assignment_allowed(guide):
                        continue
                    if not candidate.is_overstaffed():
                        candidate.assign_guide(guide)
                        assigned = True
                        break
                    # The time is overstaffed, so keep going down the preference list
                
                if not assigned:
                    direct.append(guide)
        
        if len(direct) > 0:
            # Now we just have to assign people to the first available time in preference order, 
            # no matter its staffing level.
            for guide in direct:
                assigned = False
                for time in guide.saturday_rank:
                    candidate = self.__saturday_map[time]
                    if not candidate.is_assignment_allowed(guide):
                        continue
                    candidate.assign_guide(guide)
                    assigned = True
                    break
                
                if not assigned:
                    unable.append(guide)
        
        if len(unable) > 0:
            for guide in unable:
                print(f"[WARN] Unable to assign {guide.name} to a Saturday due to availability.")
        
        print("[INFO] Saturday time assignment completed!")
        print("[INFO] Verifying staffing levels...")
        
        # Gather data to ensure no tours are understaffed or overstaffed
        understaffed: list[TourTime] = []
        for tour_time in self.__saturday_times:
            if tour_time.is_understaffed():
                print(f"[WARN] {tour_time.get_time_date()} is understaffed, with group sizes of {tour_time.get_group_size()} possible.")
                understaffed.append(tour_time)
            if tour_time.is_overstaffed():
                print(f"[INFO] {tour_time.get_time_date()} is overstaffed, with group sizes of {tour_time.get_group_size()} possible.")
        
        print("[INFO] Done verifying staffing levels!")
        
        # If we need to fix understaffed issues, then do this:
        if (not ALLOW_UNDERSTAFFED_SATURDAYS) and len(understaffed) > 0:
            print(f"[INFO] Fixing {len(understaffed)} understaffed tour times...")
            max_staffing_level: int = 1
            while len(understaffed) > 0:
                for time in understaffed.copy():
                    # Keep adding guides until the time is properly staffed
                    while time.is_understaffed():
                        best_fit: TourGuide | None = None
                        best_rank: int = len(self.__saturday_times)
                        # Get all the guides (last first) guide and check if they're available
                        for i in range(len(self.__guides) - 1, -1, -1):
                            # If we're allowed to assign this guide and they are not busier
                            # than the busiest guide, then check if they're a candidate
                            if time.is_assignment_allowed(self.__guides[i]) and len(self.__guides[i].assigned_saturday_ids) <= max_staffing_level:
                                guide_rank: int = self.__guides[i].get_saturday_rank(time.time)
                                if guide_rank == -1:
                                    print(f"[WARN] {self.__guides[i].name} did not rank {time.get_time_date()}. Ignoring this guide for assignment to this time.")
                                    continue
                                if guide_rank < best_rank:
                                    # Go through until we find the best candidate
                                    best_fit = self.__guides[i]
                                    best_rank = guide_rank
                        
                        if best_fit is None:
                            print(f"[WARN] Cannot assign sufficient guides to {time.time} due to no available guides")
                            understaffed.remove(time)
                            break
                        
                        time.assign_guide(best_fit)
                        max_staffing_level = max(max_staffing_level, best_fit.num_assigned_saturdays())
            
            print(f"[INFO] Rectified Saturday staffing. The maximum number of Saturdays assigned to one guide is: {max_staffing_level}")
        
        
        print("[INFO] Done verifying staffing levels!")
        print("[INFO] Saturday scheduling complete!")
