# Author: Jared Contant
# Since: 2026-05-07
# Description: Contains the data about each tour time needed to accomplish scheduling.


from tour_guide import TourGuide
from tour_time import TourTime, get_tour_times
from data_extract import get_tour_guides

# The number of tour times to assign per tour guide (should be 1 for weekly assignment)
TARGET_NUM_TIMES = 1

MAX_GROUP_SIZE = 40
MIN_GROUP_SIZE = 20


# ---------------------------------FUNCTION SECTION---------------------------------

class Schedule:
    """A class that represents one generated schedule given the input tour guides, tour times, and 
    set parameters.
    """
    
    def __init__(self, min_group_size: int, max_group_size: int, target_num_times: int, 
                 guides: list[TourGuide], times: list[TourTime]) -> None:
        self.__min_group_size = min_group_size
        self.__max_group_size = max_group_size
        self.__target_num_times = target_num_times
        self.__guides = guides
        self.__times = times
        self.__done = False
    
    
    def get(self):
        if not self.__done: return None
        return self.__times
    
    
    def run(self) -> None:
        # TODO
        pass