"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # just keep track of the most amount of meetings happening at a given time. return the highest count
        # create a start time array
        # create an end time array
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        maxCount, currCount = 0, 0 # max Count is the result, current count is what we compare to
        s, e = 0, 0 # our pointers, one for the start array, one for the end array

        while s < len(intervals):
            if start[s] < end[e]:
                currCount += 1
                maxCount = max(maxCount, currCount)
                s += 1
            
            else:
                currCount -= 1
                e += 1
        
        return maxCount



        