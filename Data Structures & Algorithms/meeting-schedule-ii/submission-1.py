"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x:x.start)
        store=[]
        # we have sorted them out here and also intialized our heap or list
        for interval in intervals:
            #we start iterateing through intervals
            if store and interval.start >= store[0]:
                heapq.heappop(store)
            heapq.heappush(store,interval.end)

        return len(store)