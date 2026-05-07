# Author: Jared Contant
# Since: 2026-05-06
# Description: Contains the data about each tour time needed to accomplish scheduling.

MIN_PEOPLE_PER_GUIDE = 10

TOUR_DATA = [
    {
        "id": 0,
        "name" : "Monday 9:30am",
        "times_given" : 5,
        "average_num_visitors" : 70,
        "exclude" : [1]
    },
    {
        "id" : 1,
        "name" : "Monday 3:00pm",
        "times_given" : 4,
        "average_num_visitors" : 100,
        "exclude" : [0]
    },
    {
        "id" : 2,
        "name" : "Tuesday 9:45am",
        "times_given" : 6,
        "average_num_visitors" : 50,
        "exclude" : [3]
    },
    {
        "id" : 3,
        "name" : "Tuesday 3:00pm",
        "times_given" : 5,
        "average_num_visitors" : 90,
        "exclude" : [2]
    },
    {
        "id" : 4,
        "name" : "Thursday 9:45am",
        "times_given" : 7,
        "average_num_visitors" : 70,
        "exclude" : [5]
    },
    {
        "id" : 5,
        "name" : "Thursday 3:00pm",
        "times_given" : 5,
        "average_num_visitors" : 90,
        "exclude" : [4]
    },
    {
        "id" : 6,
        "name" : "Friday 9:45am",
        "times_given" : 7,
        "average_num_visitors" : 130,
        "exclude" : [7]
    },
    {
        "id" : 7,
        "name" : "Friday 3:00pm",
        "times_given" : 7,
        "average_num_visitors" : 130,
        "exclude" : [6]
    },
    {
        "id" : 8,
        "name" : "Saturday 9:30am",
        "times_given" : 7,
        "average_num_visitors" : 200,
        "exclude" : [9]
    },
    {
        "id" : 9,
        "name" : "Saturday 10:45am",
        "times_given" : 7,
        "average_num_visitors" : 200,
        "exclude" : [8]
    },
]