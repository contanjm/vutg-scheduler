# Author: Jared Contant
# Since: 2026-05-06
# Description: Contains a class which enables easy encapsulation of tour guide data.


class TourGuide:
    """A mainly data-focused class which represents a tour guide for scheduling.
    """
    def __init__(self, name: str, email: str, availabile_times=[], allowed_colead=True) -> None:
        self.name = name
        self.email = email
        self.availabile_times = list(availabile_times)
        self.allowed_colead = allowed_colead
        self.assigned_times = []
        self.assigned_ids = []
    
    
    def num_available_times(self) -> int:
        return len(self.availabile_times)
    
    
    def is_available(self, time: str) -> bool:
        for t in self.availabile_times:
            if t == time:
                return True

        return False
    
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, self.__class__):
            return False
        return self.email == other.email
    
    
    def __ne__(self, other) -> bool:
        return not self.__eq__(other)
    
    
    def __lt__(self, other) -> bool:
        if not isinstance(other, self.__class__):
            print(f"[ERROR] Critical: attempted to verify TourGuide < {other.__class__}")
            exit(1)
        return self.availabile_times < other.availabile_times
    
    
    def is_assigned(self) -> bool:
        return self.assigned_times == 0
    
    
    def __str__(self) -> str:
        """Gets the tour guide's name and email address

        Returns:
            str: This tour guide's name in the form \"Name (email)\"
        """
        return f"{self.name} ({self.email})"
    
    
    def get_data(self) -> str:
        return f"Tour Guide: {str(self)}\nAssigned tour times: {self.assigned_times}"


class GuideQueue:
    """Holds a priority queue which contains tour guides sorted in order of least available times
    to most available times.
    """
    
    def __init__(self, guides: list[TourGuide]) -> None:
        self.__guides = guides
        self.sort()
    
    
    def sort(self) -> None:
        self.__guides = self.__merge_sort(self.__guides)
    
    
    def __merge_sort(self, lst: list[TourGuide]) -> list[TourGuide]:
        if len(lst) < 2:
            return lst
        
        mid = len(lst) // 2
        bottom = list(lst[:mid])
        top = list(lst[mid:])
        
        # Sort the lists
        bottom = self.__merge_sort(bottom)
        top = self.__merge_sort(top)
        
        # Merge sorted lists into a single list
        curTop = 0
        curBottom = 0
        sort = []
        while curTop < len(top) or curBottom < len(bottom):
            if curTop == len(top):
                sort.extend(bottom[len(bottom) - curBottom:])
                curBottom = len(bottom)
            elif curBottom == len(bottom):
                sort.extend(top[len(top) - curTop:])
                curTop = len(top)
            elif top[curTop] < bottom[curBottom]:
                sort.append(top[curTop])
                curTop += 1
            else:
                sort.append(bottom[curBottom])
                curBottom += 1

        return sort
    
    
    def __len__(self) -> int:
        return len(self.__guides)
    
    
    def is_empty(self) -> bool:
        return len(self) == 0
    
    
    def peek(self) -> TourGuide:
        return self.__guides[0]
    
    
    def pop(self) -> TourGuide:
        return self.__guides.pop(0)