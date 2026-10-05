class Meet:
    def __init__(self, start, end) -> None:
        self.start = start
        self.end = end
        # self.duration = end - start

def maxMeetings(start, end):
    meetings = []
    for i in range(len(start)):
        meetings.append(Meet(start[i], end[i]))
    
    # meetings.sort(key=lambda x: (x.duration, x.start))
    # Take meeting which end faster
    meetings.sort(key=lambda x: (x.end, x.start))
    
    free_time = 0
    total_meets = 0
    
    for meet in meetings:
        if meet.start > free_time:
            total_meets += 1
            free_time = meet.end
    
    return total_meets

print(maxMeetings([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]))