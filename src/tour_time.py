# Author: Jared Contant
# Since: 2026-05-06
# Description: Contains the data about each tour time needed to accomplish scheduling.

from tour_guide import TourGuide
from settings import MAX_GROUP_SIZE, TOUR_DATA, ENABLE_SATURDAY, TOUR_DATA_SATURDAY, MIN_GROUP_SIZE


class TourTime:
    """A class that represents one tour time in a given scheduling scheme. Should not be shared 
    among schedulers, and should be discarded at the end of one scheduling event.
    """
    def __init__(self, id: int, time: str, date: str | None, times_given: int, 
                 max_visitors: int, exclude_ids: list[int]) -> None:
        """Initializes all fields associated with the Tour Time object.

        Args:
            id (int): The id number of this tour time within a given scheduling system. Should not 
            be repeated within a system.
            time (str): The time of this tour time, in the format: \"DayOfWeek, hh:mm(am/pm)\"
            date (str/None): The date this tour will take place, or None if the assignments are 
            weekly.
            times_given (int): The number of times this tour will be given. (Only if a weekly tour 
            and date is None)
            max_visitors (int): The maximum number of visitors possible for this tour time.
            exclude_ids (list[int]): The ID numbers to exclude if a tour guide is assigned to a 
            specific time.
        """
        self.id = id
        self.time = time
        self.date = date
        self.times_given = times_given
        self.max_visitors = max_visitors
        self.exclude_ids = exclude_ids
        self._guides_assigned: list[TourGuide] = []
        
        if self.date is None:
            self.times_given = times_given
            
    
    def assign_guide(self, guide: TourGuide) -> bool:
        if guide not in self._guides_assigned: 
            self._guides_assigned.append(guide)
            guide.assigned_times.append(self.get_time_date())
            guide.assigned_ids.append(self.id)
            return True
        return False
    
    
    def is_assignment_allowed(self, guide: TourGuide) -> bool:
        """Ensures that we are allowed to add a specific tour guide by checking that none of the 
        guide's pre-existing assignments fall our exclude list.

        Args:
            guide (TourGuide): The guide that we are to verify can be added to this time.

        Returns:
            bool: True if the tour guide in question has assignments that we must exclude, false
            otherwise.
        """
        # If the guide is not assigned, then we can't be on the excluded list
        if guide.is_unassigned(): return True
        
        # Else, check that we don't restrict any of the previously assigned ids
        for bad_id in self.exclude_ids:
            if bad_id in guide.assigned_ids: 
                # We're banned! Oh no!
                return False
        
        # Also check that the guide is not already assigned to us
        if guide in self._guides_assigned:
            return False
        
        return True
    
    
    def is_empty(self) -> bool:
        return self.num_guides_assigned() == 0
        
    
    def num_guides_assigned(self) -> int:
        return len(self._guides_assigned)
    
    
    def get_assigned_guides(self) -> list[TourGuide]:
        return self._guides_assigned
    
    
    def _remove_guide(self, index: int) -> TourGuide:
        # Handle index out of bounds error
        if index >= len(self._guides_assigned):
            raise IndexError(f"[ERROR] Index {index} out of bounds for list length \
                {len(self._guides_assigned)} when attempting to remove a guide as assigned.")
        
        # Remove the time entry from the guide's list
        guide: TourGuide = self._guides_assigned[index]
        for time_entry in guide.assigned_times:
            if time_entry == self.get_time_date():
                guide.assigned_times.remove(time_entry)
                guide.assigned_ids.remove(self.id)
        
        # Pop the item from the list
        return self._guides_assigned.pop(index)
    
    
    def remove_guide(self, to_remove: TourGuide):
        """Removes the specified tour guide from the assigned guides to this time. Will return the 
        guide if the object was found, or will return None if no such tour guide was found.

        Args:
            to_remove (TourGuide): The TourGuide object to remove from the assigned list.
        Returns:
            TourGuide: The tour guide that was found and removed successfully, or None if the 
            requested guide was not found.
        """
        if to_remove in self._guides_assigned:
            return self._remove_guide(self._guides_assigned.index(to_remove))
        return None
    
    
    def remove_guide_email(self, to_remove: str):
        """Removes the specified tour guide from the assigned guides to this time. Will return the 
        guide if the object was found, or will return None if no such tour guide was found.

        Args:
            to_remove (str): The TourGuide email to remove from the assigned list.
        Returns:
            TourGuide: The tour guide that was found and removed successfully, or None if the 
            requested guide was not found.
        """
        guide: TourGuide
        for guide in self._guides_assigned:
            if guide.email == to_remove:
                return self.remove_guide(guide)
        return None
            
            
    def has_assigned(self, to_check) -> bool:
        """Determines if the given tour guide is assigned to this tour time. Will accept either a 
        tour guide object or email address to make this determination. 

        Args:
            to_check (TourGuide, str): The TourGuide object or associated email string to check
            for assignment in this tour time.

        Returns:
            bool: True if the given tour guide is assigned to this tour time, False if the guide is 
            not assigned or if the argument was invalid.
        """
        if type(to_check) is str:
            guide: TourGuide
            for guide in self._guides_assigned:
                if guide.email == to_check:
                    return True
            return False
        elif isinstance(to_check, TourGuide):
            return to_check in self._guides_assigned
        else: 
            print("[WARN] Type passed to has_assigned is not of string or Tour Guide type. \
                Behavior may be unexpected as method returns False unconditionally.")
            return False
        
        
    def get_group_size(self) -> float:
        """Gets the maximum group size with the number of guides assigned assuming the tour time is 
        full.

        Returns:
            float: The ratio of visitors to tour guides assigned to this tour time.
        """
        if self.num_guides_assigned() == 0:
            return float("inf")
        return self.max_visitors / self.num_guides_assigned()

    
    def get_capacity_score(self) -> float:
        """Gets the current guide load of this tour time relative to its maximum guide load. 
        Lower scores indicate the tour time is better staffed because each guide needs to take 
        fewer guests. Biasing toward a time should thus decrease its score. Scheduling algorithms 
        should prefer higher scores.

        Returns:
            float: The ratio of the current guide load to the maximum allowed guide load for this 
            tour time.
        """
        if self.num_guides_assigned() == 0:
            return float("inf")
        return self.get_group_size() / MAX_GROUP_SIZE
    
    
    def is_understaffed(self) -> bool:
        """Determines if this tour time is understaffed by checking if the tour group size exceeds
        the maximum set out by the MAX_GROUP_SIZE constant.

        Returns:
            bool: True if this tour is understaffed, False otherwise.
        """
        return self.get_group_size() > MAX_GROUP_SIZE
    
    
    def is_overstaffed(self) -> bool:
        """Determines if this tour time is overstaffed by checking if the tour group size is less
        than the minimum allowed size.

        Returns:
            bool: True if the tour group is understaffed, False otherwise.
        """
        return self.get_group_size() < MIN_GROUP_SIZE


    def get_time_date(self) -> str:
        """Gets the time (and date, if provided) that this tour time takes place.

        Returns:
            str: The tour time in the form \"time (date)\".
        """
        if self.date is None:
            return self.time
        return f"{self.time} ({self.date})"
    
    
    def get_guides_string(self) -> str:
        if self.is_empty(): return ""
        
        clean = ""
        for i in range(len(self._guides_assigned)):
            clean += self._guides_assigned[i].name
            if i != self.num_guides_assigned() - 1:
                clean += ", "
        
        return clean
    
    
    def get_emails(self) -> list[str]:
        if self.is_empty(): return []
        emails = []
        guide: TourGuide
        for guide in self._guides_assigned:
            emails.append(guide.email)
        return emails
        
            
    def __str__(self) -> str:
        return f"Tour time on {self.get_time_date()}\nAssigned guides ({self.num_guides_assigned()}): {self.get_guides_string()}\
\nCapacity score: {self.get_capacity_score():.3f}"


class SaturdayTime(TourTime):
    """A tour time subclass that changes the guide assignment and assignment allowed to only handle
    Saturday tour times.
    """
    def __init__(self, id: int, time: str, date: str, times_given: int, 
                 max_visitors: int, exclude_ids: list[int]):
        """Follows the same initialization pattern as TourTime

        Args:
            id (int): See super().__init__()
            time (str): See super().__init__()
            date (str): See super().__init__()
            times_given (int): See super().__init__()
            max_visitors (int): See super().__init__()
            exclude_ids (list[int]): See super().__init__()
        """
        super().__init__(id, time, date, times_given, max_visitors, exclude_ids)
    
    
    def assign_guide(self, guide: TourGuide) -> bool:
        if guide not in self._guides_assigned: 
            self._guides_assigned.append(guide)
            guide.assigned_saturdays.append(self.get_time_date())
            guide.assigned_saturday_ids.append(self.id)
            return True
        return False
    
    
    def is_assignment_allowed(self, guide: TourGuide) -> bool:
        # Check that we aren't on the guide's Saturday exclude list
        if self.time in guide.non_avail_saturdays:
            return False
        
        # If the guide is not assigned, then we can't be on the excluded list
        if guide.is_unassigned_saturday(): return True
        
        # Else, check that we don't restrict any of the previously assigned ids
        for bad_id in self.exclude_ids:
            if bad_id in guide.assigned_saturday_ids: 
                # We're banned! Oh no!
                return False
        
        # Also check that the guide is not already assigned to us
        if guide in self._guides_assigned:
            return False
        
        return True
    
    
    def _remove_guide(self, index: int) -> TourGuide:
        # Handle index out of bounds error
        if index >= len(self._guides_assigned):
            raise IndexError(f"[ERROR] Index {index} out of bounds for list length \
                {len(self._guides_assigned)} when attempting to remove a guide as assigned.")
        
        # Remove the time entry from the guide's list
        guide: TourGuide = self._guides_assigned[index]
        for time_entry in guide.assigned_saturdays:
            if time_entry == self.get_time_date():
                guide.assigned_saturdays.remove(time_entry)
                guide.assigned_saturday_ids.remove(self.id)
        
        # Pop the item from the list
        return self._guides_assigned.pop(index)


def get_tour_times(get_saturday: bool=False) -> list[TourTime]:
    """Gets a list of TourTime objects loaded based on the data found in the TOUR_DATA constant 
    dictionary. May return the Saturday tour times instead if passed True.
    
    Args:
        get_saturday (bool, optional): Forces this function to return the Saturday tour times 
        instead, if enabled. Defaults to False.
    
    Raises:
        RuntimeError: If the user is attempting to get the Saturday tour times and the 
        ENABLE_SATURDAY flag is set to FALSE.

    Returns:
        list[TourTime]: A list containing all the new tour time objects.
    """
    times = []
    time: dict
    
    if get_saturday:
        if not ENABLE_SATURDAY:
            raise RuntimeError("Cannot get Saturday tours unless the ENABLE_SATURDAY flag is enabled.")
        
        for time in TOUR_DATA_SATURDAY:
            times.append(SaturdayTime(time["id"], time["time"], time["date"], time["times_given"], 
                                time["max_visitors"], time["exclude"]))
    else:    
        for time in TOUR_DATA:
            times.append(TourTime(time["id"], time["time"], time["date"], time["times_given"], 
                                time["max_visitors"], time["exclude"]))
    
    return times
