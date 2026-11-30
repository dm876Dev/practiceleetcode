#MIXED PATTERNS - Solutions
#Intervals, in-place linked list reversal, heap / priority queue, problems that don't follow one of my main patterns (classified in each Strategy section),
#string parsing and DFS / graph + tree problems.


# ======================================================================================================
#1. Merge Intervals (LC 56)
# ======================================================================================================

#1. Restate the problem
#"So we're given a list of intervals [start, end], and we need to merge every group of overlapping intervals and return the
# non-overlapping intervals that cover the same ranges."

#2. Clarifying questions
#Is the input already sorted by start? (If yes I can skip the sort and the whole thing is O(n).)
#May I reorder the input, or does it have to stay untouched? (Sorting a copy costs O(n) extra space.)
#Could the intervals arrive as a stream? (Then I'd keep a sorted structure instead of sorting once.)

#3. Strategy/method, trade offs
#Pattern: This is an interval merging problem. Sorting by start time puts overlapping intervals next to each other, so I can merge them in one pass.
#- Alternatives I considered: comparing every pair and merging repeatedly, O(n^2). A sweep line over start/end events, also O(n log n).
#- I'm going with sort + merge because after sorting by start, overlapping intervals are neighbors, so one pass is enough.
#- Trade off: the sort dominates at O(n log n), and I need O(n) space for the output (plus a copy if I can't reorder the input).

#4. Edge cases
#Touching intervals [1,4] and [4,5] -> they merge, so the check is start <= end, not start < end.
#One interval fully inside another [1,10] and [2,3] -> the end must stay 10, which is why we take the max.
#Single interval or all disjoint -> returned unchanged.

#PSEUDOCODE
# FUNCTION merge(intervals):
#     sort intervals by start                                      # overlapping intervals become neighbors
#     merged = [copy of the first interval]
#     FOR each (start, end) in the remaining intervals:
#         IF start <= merged.last.end:                             # overlaps (or touches) the last merged interval
#             merged.last.end = max(merged.last.end, end)          # extend it, max because the new one may sit fully inside
#         ELSE: append [start, end] to merged                      # a gap, so it starts a new merged interval
#     RETURN merged

#1st solution- Sort by Start, Then Merge
from typing import List
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Time: O(n log n), Space: O(n) for the output
        if not intervals:
            return []
        intervals = sorted(intervals, key=lambda x: x[0])  #sort a copy by start, so overlapping intervals end up next to each other
        merged = [intervals[0][:]]  #the current merged interval (copied so we never edit the caller's lists)
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:  #overlaps (or touches) the last merged interval
                merged[-1][1] = max(merged[-1][1], end)  #extend it, max because the new interval can sit fully inside
            else:
                merged.append([start, end])  #a gap, so this starts a new merged interval
        return merged

# 1st Solution Logic:
# Sort the intervals by start time so overlapping intervals are next to each other.
# Start the result with the first interval.
# For each next interval, compare its start with the end of the last interval in the result.
# If they overlap or touch, extend the end to the larger of the two end values. Otherwise, add a new interval.
# Example: [[1,3],[2,6],[8,10]] becomes [[1,6],[8,10]].
#- Time: O(n log n)  the sort, then one linear pass.
#- Space: O(n)  the output (and the sorted copy).

# 1st Solution Follow ups:
# Q: Why max(...) when extending, instead of just using the new end?
# A: The new interval can sit fully inside, like [1,10] then [2,3], and using its end would shrink the merged interval.
#
# Potential interview follow up- Insert Interval (LC 57): the list is already sorted and non-overlapping, insert one new interval and merge, in O(n)?
# Yes. No sort needed: copy everything that ends before the new one, merge everything that overlaps it, then copy the rest.
from typing import List
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # Time: O(n), Space: O(n)
        res, i, n = [], 0, len(intervals)
        while i < n and intervals[i][1] < newInterval[0]:  #1) intervals that end before the new one starts, untouched
            res.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= newInterval[1]:  #2) intervals that overlap the new one, fold them into it
            newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
            i += 1
        res.append(newInterval)
        res.extend(intervals[i:])  #3) intervals that start after the new one ends, untouched
        return res

#2nd Solution- Sweep Line (start / end events)
from typing import List
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Time: O(n log n), Space: O(n)
        events = []
        for s, e in intervals:
            events.append((s, 0))  #0 = an interval starts (sorts before an end at the same time, so touching intervals merge)
            events.append((e, 1))  #1 = an interval ends
        events.sort()
        res, depth, cur_start = [], 0, 0
