# Author: Jared Contant
# Since: 2026-05-06
# Description: Contains a class which enables easy encapsulation of tour guide data.


class TourGuide:
    """A mainly data-focused class which represents a tour guide for scheduling.
    """
    def __init__(self, name: str, email: str, availabile_times=[], allowed_colead=True, 
                 non_avail_saturdays: list[str]=[], saturday_rank: list[str]=[]) -> None:
        """Creates a TourGuide object and initalizes the required data fields.

        Args:
            name (str): The tour guide's name in First Last format.
            email (str): The tour guide's email address.
            availabile_times (list, optional): The regular times at which this tour guide is
            available. Defaults to [].
            allowed_colead (bool, optional): If this Tour Guide is allowed to give a colead. To be
            used for future implementations. Defaults to True.
            non_avail_saturdays (list[str], optional): The Saturday times at which this guide is
            not available. Defaults to [].
            saturday_rank (list[str], optional): The complete rank of all Saturday times, with
            lower indices indicating higher priority. Defaults to [].
        """
        self.name = name
        self.email = email
        self.availabile_times: list[str] = list(availabile_times)
        self.allowed_colead = allowed_colead
        self.non_avail_saturdays = non_avail_saturdays
        self.assigned_times: list[str] = []
        self.assigned_ids: list[int] = []
        self.assigned_saturdays: list[str] = []
        self.assigned_saturday_ids: list[int] = []
        self.saturday_rank = saturday_rank
    
    
    def num_available_times(self) -> int:
        """Gets the number of non-Saturday times for which this guide is available.

        Returns:
            int: The number of available times.
        """
        # NOTE: I should make this accurately reflect the number of tour times, not just the number
        # of times dring the week. This is currently only accurate for weekday tour times.
        return len(self.availabile_times)
    
    
    def is_available(self, time: str) -> bool:
        """Determines if this guide is available at the given time string.
        
        Note: Not to be confused with is_available_saturday(str), which should be used for Saturday
            times.

        Args:
            time (str): The time to check for availability.

        Returns:
            bool: True if this TourGuide contains that time string, false otherwise.
        """
        for t in self.availabile_times:
            if t == time:
                return True

        return False
    
    
    def is_available_saturday(self, time: str) -> bool:
        """Determines if this fuide is available at the given Saturday string.

        Args:
            time (str): The time string to check for availability.

        Returns:
            bool: True if this TourGuide contains this Saturday time string, False otherwise.
        """
        for t in self.non_avail_saturdays:
            if t == time:
                return False
            
        return True
    
    
    def get_saturday_rank(self, time: str) -> int:
        """Gets the rank of the passed Saturday time. The lower the rank, the higher the guide's
        preference for the time.

        Args:
            time (str): The time to get the ranking of.

        Returns:
            int: The ranking of the time, or -1 if the rank could not be found.
        """
        for i in range(len(self.saturday_rank)):
            if self.saturday_rank[i] == time:
                return i
        
        return -1
    
    
    def num_assigned_saturdays(self) -> int:
        """Gets the number of Saturday times this TourGuide is assigned to.

        Returns:
            int: The number of assigned Saturday times.
        """
        return len(self.assigned_saturday_ids)
    
    
    def __eq__(self, other) -> bool:
        """Determines if two TourGuides are the same person by getting the object type and email.

        Args:
            other (any): The object to compare with this TourGuide.

        Returns:
            bool: True if both classes are TourGuides and have the same email, True otherwise.
        """
        if not isinstance(other, self.__class__):
            return False
        return self.email == other.email
    
    
    def __ne__(self, other) -> bool:
        """Determines if two TourGuides are not the same person via the object type and email.

        Args:
            other (any): The object to compare with this TourGuide.

        Returns:
            bool: False if both classes are TourGuides and have the same email, True otherwise.
        """
        return not self.__eq__(other)
    
    
    def __lt__(self, other) -> bool:
        """Determines if the passed object is a TourGuide and if its number of available regular
        times is less than the passed tour guide.
        
        NOTE: This is not a reciprocal operation to TourGuide.__eq__()

        Args:
            other (any): The object to check.

        Raises:
            TypeError: If the passed object is not a TourGuide.

        Returns:
            bool: True if this TourGuide has fewer available times than the passed TourGuide.
        """
        if not isinstance(other, self.__class__):
            print(f"[ERROR] Critical: attempted to verify TourGuide < {other.__class__}")
            raise TypeError("Type mismatch between TourGuide and other object.")
        return self.num_available_times() < other.num_available_times()
    
    
    def __le__(self, other) -> bool:
        """Determines if the passed object is a TourGuide and if its number of available regular
                times is less than or equal to the passed tour guide.
                
                NOTE: This is not a reciprocal operation to TourGuide.__eq__()
        
                Args:
                    other (any): The object to check.
        
                Raises:
                    TypeError: If the passed object is not a TourGuide.
        
                Returns:
                    bool: True if this TourGuide has fewer or the same number of available times 
                    than the passed TourGuide.
                """
        if not isinstance(other, self.__class__):
            print(f"[ERROR] Critical: attempted to verify TourGuide < {other.__class__}")
            raise TypeError("Type mismatch between TourGuide and other object.")
        return self.num_available_times() <= other.num_available_times()
    
    
    def is_unassigned(self) -> bool:
        """Determines if this TourGuide is not assigned to any regular (non-Saturday) tour times.

        Returns:
            bool: True if this TourGuide is not assigned to any regular tour times, False otherwise.
        """
        return len(self.assigned_times) == 0
    
    
    def is_unassigned_saturday(self) -> bool:
        """Determines if this TourGuide is not assigned to any Saturday tour times.

        Returns:
            bool: True if this TourGuide is not assigned to any Saturday times, False otherwise.
        """
        return len(self.assigned_saturday_ids) == 0
    
    
    def __str__(self) -> str:
        """Gets the tour guide's name and email address

        Returns:
            str: This tour guide's name in the form \"Name (email)\"
        """
        return f"{self.name} ({self.email})"
    
    
    def get_last_first(self) -> str:
        """Gets this TourGuide's name in last, first format.

        Returns:
            str: This guide's name in last, first format.
        """
        word_list = self.name.split()
        first_name = word_list[0]
        name = " ".join(word_list[1:]) + ", " + first_name
        return name
        
    
    def get_data(self) -> str:
        """Gets a string representation of this TourGuide which contains its assigned tour times.

        Returns:
            str: The tour guide's name and email followed by its assigned tour times.
        """
        return f"Tour Guide: {str(self)}\nAssigned tour times: {self.assigned_times}"


class GuideQueue:
    """Holds a priority queue which contains tour guides sorted in order of least available times
    to most available times.
    """
    
    def __init__(self, guides: list[TourGuide]) -> None:
        """Creates a new GuideQueue which contains a sorted list of the passed TourGuide objects in 
        a shallow-copy list of the originally passed one.

        Args:
            guides (list[TourGuide]): The tour guides to add to the queue.
        """
        self.__guides = guides.copy()
        self.__index = 0
        self.sort()
        
    
    def _is_less_available(self, guide1: TourGuide, guide2: TourGuide) -> bool:
        """Determines if a guide is less available than or equally as available as another guide

        Args:
            guide1 (TourGuide): The first guide to check.
            guide2 (TourGuide): The second guide to check.

        Returns:
            bool: True if guide1 <= guide2 (uses overridden operator to check if guide1 has fewer
            weekday times marked as available), False otherwise.
        """
        return guide1 <= guide2
    
    
    def sort(self) -> None:
        """Sorts the list of tour guides, with fewest time assignments first in the queue. Note 
        this function is called automatically upon object initialization.
        """
        self._merge_sort(self.__guides, 0, len(self.__guides) - 1)
       
    
    def _merge_sort(self, lst: list[TourGuide], left: int, right: int) -> None:
        """Sorts the list in-place with the TourGuide with the lowest number of available regular
        times at the front.

        Args:
            lst (list[TourGuide]): The list of TourGuides to sort.
            left (int): The left index to sort.
            right (int): The right index to sort.
        """
        if left < right:
            mid = left + ((right - left) // 2)
            self._merge_sort(lst, left, mid)
            self._merge_sort(lst, mid + 1, right)
            self._merge(lst, left, mid, right)
    
    
    def _merge(self, lst: list[TourGuide], left: int, mid: int, right: int) -> None:
        """Merges two sublists of a TourGuide list together in stable-sorted order.

        Args:
            lst (list[TourGuide]): The whole list from which to merge
            left (int): The left-hand limit of the merge
            mid (int): The middle index of the merge.
            right (int): The right-hand index of the merge.
        """
        num_left = mid - left + 1
        num_right = right - mid
        
        # Init left and right lists
        left_lst: list[TourGuide] = [None] * num_left # type: ignore
        right_lst: list[TourGuide] = [None] * num_right # type: ignore
        
        # Fill left and right lists with the tour guides from the main list
        for i in range(num_left):
            left_lst[i] = lst[left + i]
        for i in range(num_right):
            right_lst[i] = lst[mid + 1 + i]
        
        cur_left = cur_right = 0
        lst_i = left
        
        # Merge the two lists together according to which has the lowest availability at the given
        # index.
        while cur_left < num_left and cur_right < num_right:
            if self._is_less_available(left_lst[cur_left], right_lst[cur_right]):
                lst[lst_i] = left_lst[cur_left]
                cur_left += 1
            else:
                lst[lst_i] = right_lst[cur_right]
                cur_right += 1
            lst_i += 1
        
        while cur_left < num_left:
            lst[lst_i] = left_lst[cur_left]
            cur_left += 1
            lst_i += 1
        while cur_right < num_right:
            lst[lst_i] = right_lst[cur_right]
            cur_right += 1
            lst_i += 1

    
    def __len__(self) -> int:
        """Gets the total number of guides in the queue, regardless of if they've already been 
        dequeued.

        Returns:
            int: The total number of guides in the queue.
        """
        return len(self.__guides)
    
    
    def is_empty(self) -> bool:
        """Checks if the queue has been exhausted.

        Returns:
            bool: True if the current index is greater than the length of the list of guides, False
            otherwise.
        """
        return self.__index == len(self)
    
    
    def peek(self) -> TourGuide:
        """Gets the first object in the queue without removing it.

        Returns:
            TourGuide: The TourGuide which is the first object in the queue.
        """
        return self.__guides[self.__index]
    
    
    def pop(self) -> TourGuide:
        """Removes and returns the first item in the queue, or the TourGuide with the fewest 
        available times.

        Returns:
            TourGuide: The first guide in the list which was just removed from the queue.
        """
        if self.is_empty():
            raise IndexError("Attempted to get element when queue is empty")
        self.__index += 1
        return self.__guides[self.__index - 1]
    
    
    def reset(self) -> None:
        """Resets the queue to its original state with all TourGuides left available to consume
        """
        self.__index = 0


    def __str__(self) -> str:
        """Returns a text representation of the queue, including the tour guide and its index in the
        queue.

        Returns:
            str: A string representation of this GuideQueue.
        """
        queue = "Tour guide queue:\n"
        for i in range(len(self)):
            queue += (f"  {i}: {self.__guides[i].name} ({len(self.__guides[i].availabile_times)}" + 
            " available time(s))\n")
        
        return queue


class SaturdayGuideQueue(GuideQueue):
    """Holds a priority queue which contains tour guides sorted in order of least available Saturday
    times to most available Saturday times.
    """
    
    def __init__(self, guides: list[TourGuide]) -> None:
        """Creates a new SaturdayGuideQueue. See super().__init__() for more details on creation
        of the underlying data structure.

        Args:
            guides (list[TourGuide]): See super().__init__()
        """
        super().__init__(guides)
    
    
    def _is_less_available(self, guide1: TourGuide, guide2: TourGuide) -> bool:
        """An overridden version which instead determines if one guide has at least as many
        Saturdays marked unavailable as the other (i.e. is available for fewer Saturday tours).

        Args:
            guide1 (TourGuide): The first guide to check.
            guide2 (TourGuide): The second guide to check.

        Returns:
            bool: True if guide1 is less available or equally as available as guide2 on Saturday.
        """
        return len(guide1.non_avail_saturdays) >= len(guide2.non_avail_saturdays)
