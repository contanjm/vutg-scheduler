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
    