# Author: Jared Contant
# Since: 2026-05-06
# Description: Contains a class which enables easy encapsulation of tour guide data.


class TourGuide:
    """A mainly data-focused class which represents a tour guide for scheduling.
    """
    def __init__(self, name: str, email: str, availabile_times=[], allowed_colead=True, 
                 non_avail_saturdays: list[str]=[], saturday_rank: list[str]=[]) -> None:
        self.name = name
        self.email = email
        self.availabile_times = list(availabile_times)
        self.allowed_colead = allowed_colead
        self.non_avail_saturdays = non_avail_saturdays
        self.assigned_times = []
        self.assigned_ids = []
        self.assigned_saturdays = []
        self.assigned_saturday_ids = []
        self.saturday_rank = saturday_rank
    
    
    def num_available_times(self) -> int:
        return len(self.availabile_times)
    
    
    def is_available(self, time: str) -> bool:
        for t in self.availabile_times:
            if t == time:
                return True

        return False
    
    
    def is_available_saturday(self, time: str) -> bool:
        for t in self.non_avail_saturdays:
            if t == time:
                return False
            
        return True
    
    
    def get_saturday_rank(self, time: str) -> int:
        for i in range(len(self.saturday_rank)):
            if self.saturday_rank[i] == time:
                return i
        
        return -1
    
    
    def num_assigned_saturdays(self) -> int:
        return len(self.assigned_saturday_ids)
    
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, self.__class__):
            return False
        return self.email == other.email
    
    
    def __ne__(self, other) -> bool:
        return not self.__eq__(other)
    
    
    def __lt__(self, other) -> bool:
        if not isinstance(other, self.__class__):
            print(f"[ERROR] Critical: attempted to verify TourGuide < {other.__class__}")
            raise TypeError("Type mismatch between TourGuide and other object.")
        return self.num_available_times() < other.num_available_times()
    
    
    def __le__(self, other) -> bool:
        if not isinstance(other, self.__class__):
            print(f"[ERROR] Critical: attempted to verify TourGuide < {other.__class__}")
            raise TypeError("Type mismatch between TourGuide and other object.")
        return self.num_available_times() <= other.num_available_times()
    
    
    def is_unassigned(self) -> bool:
        return len(self.assigned_times) == 0
    
    
    def is_unassigned_saturday(self) -> bool:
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
        word_list = self.name.split(" ")
        name = word_list[-1:][0] + ", "
        name += " ".join(word_list[:-1])
        return name
        
    
    def get_data(self) -> str:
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
    
    
    def sort(self) -> None:
        """Sorts the list of tour guides, with fewest time assignments first in the queue. Note 
        this function is called automatically upon object initialization.
        """
        self.__merge_sort(self.__guides, 0, len(self.__guides) - 1)
       
    
    def __merge_sort(self, lst: list[TourGuide], left: int, right: int) -> None:
        if left < right:
            mid = left + ((right - left) // 2)
            self.__merge_sort(lst, left, mid)
            self.__merge_sort(lst, mid + 1, right)
            self.__merge(lst, left, mid, right)
    
    
    def __merge(self, lst: list[TourGuide], left: int, mid: int, right: int) -> None:
        num_left = mid - left + 1
        num_right = right - mid
        
        left_lst: list[TourGuide] = [None] * num_left # type: ignore
        right_lst: list[TourGuide] = [None] * num_right # type: ignore
        
        for i in range(num_left):
            left_lst[i] = lst[left + i]
        for i in range(num_right):
            right_lst[i] = lst[mid + 1 + i]
        
        cur_left = cur_right = 0
        lst_i = left
        
        while cur_left < num_left and cur_right < num_right:
            if left_lst[cur_left] <= right_lst[cur_right]:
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
        return self.__index == len(self)
    
    
    def peek(self) -> TourGuide:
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
        queue = "Tour guide queue:\n"
        for i in range(len(self)):
            queue += (f"  {i}: {self.__guides[i].name} ({len(self.__guides[i].availabile_times)}" + 
            " available time(s))\n")
        
        return queue
