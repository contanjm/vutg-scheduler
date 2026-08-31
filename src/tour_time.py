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
        """Assigns a TourGuide to this TourTime after checking that we are not already assigned to
        the passed TourGuide. Adds the guide to both this object via self._guides_assigned and to
        the guide itself via adding self.id and self.get_time_date() to the guide's respective data
        fields.

        Args:
            guide (TourGuide): The guide to assign to this TourTime.

        Returns:
            bool: True if the assignment was successful, False if this was a duplicate addition
            and the assignment failed.
        """
        if guide not in self._guides_assigned: 
            self._guides_assigned.append(guide)
            guide.assigned_times.append(self.get_time_date())
            guide.assigned_ids.append(self.id)
            return True
        return False
    
    
    def is_assignment_allowed(self, guide: TourGuide) -> bool:
        """Ensures that we are allowed to add a specific tour guide by checking that none of the 
        guide's pre-existing assignments fall our exclude list and that we're not already assigned
        to this TourGuide.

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
        """Determines if this TourTime has no guides assigned.

        Returns:
            bool: True if no guides are assigned, False otherwise.
        """
        return self.num_guides_assigned() == 0
        
    
    def num_guides_assigned(self) -> int:
        """Determines the number of guides that are assigned to this TourTime.

        Returns:
            int: _description_
        """
        return len(self._guides_assigned)
    
    
    def get_assigned_guides(self) -> list[TourGuide]:
        """Gets the list of guides that are assigned to this tour times.

        Returns:
            list[TourGuide]: The list of tour guides that are assigned to this tour time.
        """
        return self._guides_assigned.copy()
    
    
    def _remove_guide(self, index: int) -> TourGuide:
        """Removes a tour guide from the list based on its index in the list.

        Args:
            index (int): The index at which to remove the TourGuide.

        Raises:
            IndexError: If the index is out of bounds for the number of TourGuides assigned.

        Returns:
            TourGuide: The TourGuide that was removed from the assigned list at the specified index.
        """
        # Handle index out of bounds error
        if index >= len(self._guides_assigned):
            raise IndexError(f"[ERROR] Index {index} out of bounds for list length \
                {len(self._guides_assigned)} when attempting to remove a guide as assigned.")
        
        # Remove the time entry from the guide's list
        guide: TourGuide = self._guides_assigned[index]
        for time_entry in guide.assigned_times.copy():
            if time_entry == self.get_time_date():
                guide.assigned_times.remove(time_entry)
                guide.assigned_ids.remove(self.id)
        
        # Pop the item from the list
        return self._guides_assigned.pop(index)
    
    
    def remove_guide(self, to_remove: TourGuide) -> TourGuide | None:
        """Removes the specified tour guide from the assigned guides to this time. Will return the 
        guide if the object was found, or will return None if no such tour guide was found.

        Args:
            to_remove (TourGuide): The TourGuide object to remove from the assigned list.
        Returns:
            TourGuide: The tour guide that was found and removed successfully.
            None: If the requested guide was not found.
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
            
            
    def has_assigned(self, to_check: TourGuide | str) -> bool:
        """Determines if the given tour guide is assigned to this tour time. Will accept either a 
        tour guide object or email address to make this determination. 

        Args:
            to_check (TourGuide | str): The TourGuide object or associated email string to check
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
        """Gets a string representation of the guides that are assigned to this TourTime.

        Returns:
            str: A comma-separated list of the TourGuides assigned to this TourTime with names
            listed in First Last format.
        """
        if self.is_empty(): return ""
        
        clean = ""
        for i in range(len(self._guides_assigned)):
            clean += self._guides_assigned[i].name
            if i != self.num_guides_assigned() - 1:
                clean += ", "
        
        return clean
    
    
    def get_emails(self) -> list[str]:
        """Gets a list of the emails of all the TourGuides assigned to this tour time.

        Returns:
            list[str]: A list containing all the emails assigned to this TourTime.
        """
        if self.is_empty(): return []
        emails = []
        guide: TourGuide
        for guide in self._guides_assigned:
            emails.append(guide.email)
        return emails
    
    
    def move_guide(self, guide: TourGuide, time) -> None:
        """Moves a tour guide from this TourTime a destination. Will bounce the operation if the
        TourGuide is not assigned to this TourTime. Will silently allow a guide that has already
        been assigned to the destination to simply be removed from this TourTime.

        Args:
            guide (TourGuide): The TourGuide to move.
            time (TourTime): The destination TourTime to move the TourGuide to.

        Raises:
            RuntimeError: If the time parameter is not of type TourTime or a subclass. Also, if the
            guide to move is not presently a member of this TourTime.
        """
        if time == self:
            return
        if not isinstance(time, self.__class__):
            raise RuntimeError(f"Cannot move a TourGuide to type {type(time).__name__}!")
        
        if self.remove_guide(guide) != None:
            time.assign_guide(guide)
        else:
            raise RuntimeError(f"Tour guide {guide.name} cannot be removed from {self.get_time_date()}\
 because they weren't assigned to that time.")
        
            
    def __str__(self) -> str:
        """A string representation of this TourTime, including the time and date, number of assigned
        guides, and a list of assigned guides.

        Returns:
            str: All of the data explained above in string form.
        """
        return f"Tour time on {self.get_time_date()}\nAssigned guides ({self.num_guides_assigned()}): {self.get_guides_string()}\
\nCapacity score: {self.get_capacity_score():.3f}"


class SaturdayTime(TourTime):
    """A tour time subclass that changes the guide assignment and assignment allowed to only handle
    Saturday tour times.
    """
    def __init__(self, id: int, time: str, date: str, times_given: int, 
                 max_visitors: int, exclude_ids: list[int]):
        """Initializes all fields associated with the Tour Time object.
        
        NOTE: Overrides super().__init__()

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
        super().__init__(id, time, date, times_given, max_visitors, exclude_ids)
    
    
    def assign_guide(self, guide: TourGuide) -> bool:
        """Assigns a TourGuide to this TourTime after checking that we are not already assigned to
        the passed TourGuide. Adds the guide to both this object via self._guides_assigned and to
        the guide itself via adding self.id and self.get_time_date() to the guide's respective data
        fields.
        
        NOTE: Overrides super().assign_guide()
        
        Args:
            guide (TourGuide): The guide to assign to this TourTime.
        
        Returns:
            bool: True if the assignment was successful, False if this was a duplicate addition
            and the assignment failed.
        """
        if guide not in self._guides_assigned: 
            self._guides_assigned.append(guide)
            guide.assigned_saturdays.append(self.get_time_date())
            guide.assigned_saturday_ids.append(self.id)
            return True
        return False
    
    
    def is_assignment_allowed(self, guide: TourGuide) -> bool:
        """Ensures that we are allowed to add a specific tour guide by checking that none of the 
        guide's pre-existing assignments fall our exclude list and that we're not already assigned
        to this TourGuide. Specifically checks according to the Guide's Saturday lists.
        
        NOTE: Overrides super().is_assignment_allowed()
        
        Args:
            guide (TourGuide): The guide that we are to verify can be added to this time.
        
        Returns:
            bool: True if the tour guide in question has assignments that we must exclude, false
            otherwise.
        """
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
        """Removes a tour guide from the list based on its index in the list.
        
        NOTE: Overrides super()._remove_guide()
        
        Args:
            index (int): The index at which to remove the TourGuide.
        
        Raises:
            IndexError: If the index is out of bounds for the number of TourGuides assigned.
        
        Returns:
            TourGuide: The TourGuide that was removed from the assigned list at the specified index.
        """
        # Handle index out of bounds error
        if index >= len(self._guides_assigned):
            raise IndexError(f"[ERROR] Index {index} out of bounds for list length \
                {len(self._guides_assigned)} when attempting to remove a guide as assigned.")
        
        # Remove the time entry from the guide's list
        guide: TourGuide = self._guides_assigned[index]
        for time_entry in guide.assigned_saturdays.copy():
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
