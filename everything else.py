#MIXED PATTERNS - Solutions
#Intervals, in-place linked list reversal, heap / priority queue, problems that don't follow one of my main patterns (classified in each Strategy section),
#string parsing, SQL, and DFS / graph + tree problems.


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
#Pattern: Sort by start + one pass merge ("overlapping intervals" signal).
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
# Sort the intervals by start, so any that overlap end up right next to each other.
# Put the first interval into merged as the current one.
# For each next interval: if its start is <= the end of the last merged one, they overlap, so set that end to max(old end, new end).
# Otherwise there's a gap, so append the new interval as its own.
# Tracing [[1,3],[2,6],[8,10]]: [1,3]. [2,6] overlaps -> [1,6]. [8,10] is a gap -> new -> [[1,6],[8,10]].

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
        for t, kind in events:
            if kind == 0:
                if depth == 0:
                    cur_start = t  #nothing was open, so a new merged interval begins
                depth += 1
            else:
                depth -= 1
                if depth == 0:  #everything open has closed, the merged interval ends here
                    res.append([cur_start, t])
        return res

# 2nd Solution Logic:
# Turn every interval into two events: a start and an end. Sort all events by time, with starts before ends on a tie.
# Walk the events and keep depth = how many intervals are currently open.
# When depth goes from 0 to 1, a merged interval begins. When it goes back to 0, it ends, so record [begin, now].

#- Time: O(n log n)  sorting 2n events.
#- Space: O(n)  the events and the output.

# 2nd Solution Follow ups:
# Q: Why is this version useful to know?
# A: The same depth counter answers "what's the most intervals open at once", which is Meeting Rooms II.


# ======================================================================================================
#2. Meeting Rooms (LC 252)
# ======================================================================================================

#1. Restate the problem
#"So we're given a list of meeting time intervals [start, end], and we need to return True if one person could attend all of them, meaning no two overlap."

#2. Clarifying questions
#If one meeting ends at 10 and the next starts at 10, is that a conflict? (Decides < vs <= in the overlap check.)
#Is the list sorted, and may I reorder it? (Sorting is the O(n log n) step.)
#Will I need the minimum number of rooms in a follow up? (That's Meeting Rooms II, same idea with a heap.)

#3. Strategy/method, trade offs
#Pattern: Sort by start + compare neighbors ("do any intervals overlap" signal).
#- Alternatives I considered: checking every pair of meetings, O(n^2). A sweep line over start/end events.
#- I'm going with sort + neighbor check because after sorting, a conflict can only be between two adjacent meetings.
#- Trade off: O(n log n) for the sort, vs O(n^2) brute force with O(1) space, and sorting reorders the input.

#4. Edge cases
#Back to back meetings [0,5] and [5,10] -> not a conflict, so the check is start < previous end.
#Empty list or one meeting -> True.
#One meeting fully inside another -> still caught, the sorted neighbor starts before the previous end.

#1st solution- Sort by Start, Check Neighbors
from typing import List
class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        # Time: O(n log n), Space: O(1) extra
        intervals = sorted(intervals, key=lambda x: x[0])  #sort by start so any conflict is between neighbors
        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i - 1][1]:  #this meeting starts before the previous one ends
                return False
        return True

# 1st Solution Logic:
# Sort the meetings by start time.
# Compare each meeting with the one right before it.
# If a meeting starts before the previous one ends, they overlap, so return False.
# If we get through the whole list, no neighbors overlap, so return True.
# Tracing [[0,30],[5,10],[15,20]]: [5,10] starts at 5 < 30 -> False.

#- Time: O(n log n)  the sort.
#- Space: O(1)  extra, apart from the sorted copy.

# 1st Solution Follow ups:
# Q: Why is checking only neighbors enough?
# A: If no neighbors overlap, each meeting ends before the next one starts, and starts only get later, so no earlier meeting can reach a later one.
#
# Potential interview follow up- Meeting Rooms II (LC 253): the MINIMUM number of rooms needed?
# Yes. Sort by start and keep a min heap of end times for the rooms in use. If the earliest ending room is free by the next start, reuse it, otherwise open a new room. The heap size is the answer.
import heapq
from typing import List
class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        # Time: O(n log n), Space: O(n)
        heap = []  #end times of the meetings currently holding a room
        for start, end in sorted(intervals, key=lambda x: x[0]):
            if heap and heap[0] <= start:  #the room that frees up earliest is free by now
                heapq.heapreplace(heap, end)  #reuse it: swap its old end time for the new one
            else:
                heapq.heappush(heap, end)  #every room is busy, open a new one
        return len(heap)

#2nd Solution- Brute Force (check every pair)
from typing import List
class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        # Time: O(n^2), Space: O(1)
        for i in range(len(intervals)):
            for j in range(i + 1, len(intervals)):
                a, b = intervals[i], intervals[j]
                if a[0] < b[1] and b[0] < a[1]:  #two intervals overlap when each starts before the other ends
                    return False
        return True

# 2nd Solution Logic:
# Take every pair of meetings.
# Two meetings overlap when each one starts before the other ends. If any pair does, return False.
# If no pair overlaps, return True.

#- Time: O(n^2)  every pair.
#- Space: O(1)  no extra structures.

# 2nd Solution Follow ups:
# Q: When is this fine?
# A: Tiny inputs, or as a correctness check for the sorted version.


# ======================================================================================================
#3. Reverse Linked List (LC 206)
# ======================================================================================================

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

#1. Restate the problem
#"So we're given the head of a singly linked list, and we need to reverse it and return the new head."

#2. Clarifying questions
#Can I rewire the existing nodes, or do I need to build new ones? (Rewiring is O(1) space.)
#Is it fine to do it iteratively, or do you want recursion? (Recursion uses O(n) call stack.)
#Could the list be very long? (Deep recursion could overflow the stack.)

#3. Strategy/method, trade offs
#Pattern: In-place pointer reversal with prev / curr / next ("reverse a linked list" signal).
#- Alternatives I considered: recursion, O(n) call stack. Copying the values into an array and writing them back reversed, O(n) space.
#- I'm going with the iterative reversal because it flips each pointer in place in one pass, O(n) time and O(1) space.
#- Trade off: I have to save curr.next before breaking the link, and the recursive version is shorter but uses O(n) stack.

#4. Edge cases
#Empty list -> None.
#Single node -> itself.
#Two nodes -> they swap.

#PSEUDOCODE
# FUNCTION reverseList(head):
#     prev = None, curr = head
#     WHILE curr:
#         nxt = curr.next                                          # save the rest of the list before we break the link
#         curr.next = prev                                         # flip this node's pointer backwards
#         prev = curr                                              # prev steps forward onto this node
#         curr = nxt                                               # curr steps forward into the saved rest
#     RETURN prev                                                  # curr fell off the end, so prev is the new head

#1st solution- Iterative (prev / curr)
from typing import Optional
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(n), Space: O(1)
        prev, curr = None, head  #prev = the already reversed part, curr = the node we're flipping
        while curr:
            nxt = curr.next  #save the rest of the list before we break the link
            curr.next = prev  #flip this node's pointer to point backwards
            prev = curr  #the reversed part now includes curr
            curr = nxt  #move on to the saved rest
        return prev  #prev is the last node we flipped, which is the new head

# 1st Solution Logic:
# Keep prev (the reversed part so far, starts empty) and curr (the next node to flip, starts at head).
# Save curr.next so we don't lose the rest of the list.
# Point curr.next back at prev, which flips that one link.
# Move prev up to curr and curr up to the saved next.
# When curr runs off the end, prev is the last node, which is the new head.
# Tracing 1->2->3: flip 1 (None<-1), flip 2 (None<-1<-2), flip 3 -> return 3->2->1.

#- Time: O(n)  every node is visited once.
#- Space: O(1)  three pointers.

# 1st Solution Follow ups:
# Q: Why save curr.next before flipping?
# A: Once curr.next points backwards, the rest of the list would be lost.
#
# Potential interview follow up- Reverse Linked List II (LC 92): reverse only the nodes from position left to right?
# Yes. Walk to the node before position left, then repeatedly take the next node and move it to the front of the segment, right - left times.
from typing import Optional
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        # Time: O(n), Space: O(1)
        dummy = ListNode(0, head)  #dummy handles the case where left == 1 and the head itself changes
        prev = dummy
        for _ in range(left - 1):  #stop at the node just before the segment
            prev = prev.next
        curr = prev.next  #curr stays the first node of the segment and ends up at its tail
        for _ in range(right - left):
            nxt = curr.next  #the node to move to the front of the segment
            curr.next = nxt.next  #unlink it
            nxt.next = prev.next  #put it in front of the current segment head
            prev.next = nxt
        return dummy.next

#2nd Solution- Recursive
from typing import Optional
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(n), Space: O(n) call stack
        if not head or not head.next:  #Base case: empty or a single node is already reversed
            return head
        new_head = self.reverseList(head.next)  #reverse everything after head, new_head is the tail of the original list
        head.next.next = head  #the node after head must now point back to head
        head.next = None  #head becomes the tail, so cut its old forward link
        return new_head

# 2nd Solution Logic:
# Base case: an empty list or a single node is already reversed, return it.
# Otherwise trust the recursion to reverse everything after head, it returns the new head.
# head.next is now the tail of that reversed part, so set head.next.next = head to append head after it.
# Set head.next = None so head becomes the new tail. Return the new head unchanged.

#- Time: O(n)  one call per node.
#- Space: O(n)  the recursion stack.

# 2nd Solution Follow ups:
# Q: Why prefer the iterative one?
# A: Same time, but O(1) space and no recursion limit for long lists.


# ======================================================================================================
#4. Merge Two Sorted Lists (LC 21)
# ======================================================================================================

#1. Restate the problem
#"So we're given the heads of two sorted linked lists, and we need to merge them into one sorted list by splicing together their nodes, and return its head."

#2. Clarifying questions
#May I reuse the existing nodes, or do I have to create new ones? (Reusing them keeps extra space at O(1).)
#When two values are equal, does it matter which list's node goes first? (Taking list1's first keeps it stable.)
#Might I be asked to merge k lists later? (Then I'd use a heap, see the follow up.)

#3. Strategy/method, trade offs
#Pattern: Two pointers + dummy head node ("merge two sorted sequences" signal).
#- Alternatives I considered: recursion, O(m + n) call stack. Dumping all values in an array and sorting, O(n log n) and ignores that they're already sorted.
#- I'm going with the iterative dummy node version because it takes the smaller front node each time, O(m + n) time and O(1) space.
#- Trade off: needs a dummy node to avoid special casing the head, and recursion is shorter but uses stack space.

#4. Edge cases
#One or both lists empty -> return the other one.
#All of one list is smaller -> the other list is attached whole at the end.
#Equal values -> both kept.

#PSEUDOCODE
# FUNCTION mergeTwoLists(list1, list2):
#     dummy = new node, tail = dummy                               # tail = the last node of the merged list so far
#     WHILE list1 AND list2:
#         IF list1.val <= list2.val: tail.next = list1, list1 = list1.next      # take the smaller front node
#         ELSE: tail.next = list2, list2 = list2.next
#         tail = tail.next                                         # the merged list grew by one
#     tail.next = list1 OR list2                                   # one list ran out, attach whatever is left of the other
#     RETURN dummy.next

#1st solution- Iterative with a Dummy Node
from typing import Optional
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(m + n), Space: O(1)
        dummy = tail = ListNode()  #dummy sits before the real head, so we never special case the first node
        while list1 and list2:  #both lists still have nodes
            if list1.val <= list2.val:  #take the smaller front node (<= keeps list1 first on ties)
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next  #the merged list grew by one node
        tail.next = list1 or list2  #at most one list has nodes left, and they're already sorted, so attach them whole
        return dummy.next  #skip the dummy

# 1st Solution Logic:
# Make a dummy node and a tail pointer that starts on it. tail is the end of the merged list so far.
# While both lists have nodes, compare their front values and link the smaller node after tail, then advance that list and tail.
# When one list runs out, the other's remaining nodes are already sorted, so link them on in one step.
# Return dummy.next, which is the real head.
# Tracing 1->2->4 and 1->3->4: 1(a), 1(b), 2, 3, 4(a), then 4(b) is attached -> 1->1->2->3->4->4.

#- Time: O(m + n)  each node is linked once.
#- Space: O(1)  we relink existing nodes.

# 1st Solution Follow ups:
# Q: Why use a dummy node?
# A: Without it I'd need a special case for which list gives the head, the dummy lets every node be attached the same way.
#
# Potential interview follow up- Merge k Sorted Lists (LC 23)?
# Yes. Keep a min heap with the current front node of each list. Pop the smallest, attach it, and push its next node. O(N log k) for N total nodes.
import heapq
from typing import List, Optional
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # Time: O(N log k), Space: O(k)
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))  #i breaks ties so Python never compares two ListNodes
        dummy = tail = ListNode()
        while heap:
            _, i, node = heapq.heappop(heap)  #the smallest front node among all k lists
            tail.next = node
            tail = node
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))  #that list's next node becomes its new front
        return dummy.next

#2nd Solution- Recursive
from typing import Optional
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(m + n), Space: O(m + n) call stack
        if not list1:  #Base case: one list is empty, the other is the answer
            return list2
        if not list2:
            return list1
        if list1.val <= list2.val:  #the smaller head stays first, and its next is the merge of the rest
            list1.next = self.mergeTwoLists(list1.next, list2)
            return list1
        list2.next = self.mergeTwoLists(list1, list2.next)
        return list2

# 2nd Solution Logic:
# Base case: if one list is empty, return the other.
# Compare the two heads. The smaller head will be first in the result.
# Set that head's next to the merge of the rest (its own next and the other whole list), and return that head.

#- Time: O(m + n)  one call per node.
#- Space: O(m + n)  the recursion stack.

# 2nd Solution Follow ups:
# Q: When would you avoid this one?
# A: With long lists, since the recursion depth equals the total number of nodes.


# ======================================================================================================
#5. Top K Frequent Elements (LC 347)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a number k, and we need to return the k most frequent elements, in any order."

#2. Clarifying questions
#Does the whole array fit in memory, or is it a stream? (A stream needs an approximate heavy hitters approach.)
#Is k usually small compared to the number of distinct values? (Small k favors the heap, k near n favors bucket sort.)
#Do I need the answer sorted by frequency, or is any order fine?

#3. Strategy/method, trade offs
#Pattern: Hash map count + min heap of size k ("top k" signal).
#- Alternatives I considered: sorting all the (num, count) pairs, O(n log n). Bucket sort by frequency, O(n).
#- I'm going with the size k min heap because it only ever holds k items, so each push/pop costs log k, O(n log k) total.
#- Trade off: O(n) space for the counts, and bucket sort beats it at O(n) when k is close to n.

#4. Edge cases
#k equals the number of distinct elements -> return all of them.
#Single element -> return it.
#Negative numbers -> fine, they're just dict keys.

#1st solution- Min Heap of Size k
import heapq
from collections import Counter
from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time: O(n log k), Space: O(n)
        count = Counter(nums)  #num -> how many times it appears
        heap = []  #min heap of (frequency, num), the weakest candidate sits on top
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))  #heap orders tuples by frequency first
            if len(heap) > k:  #more than k candidates, so the weakest has to go
                heapq.heappop(heap)
        return [num for freq, num in heap]  #the k survivors are the k most frequent

# 1st Solution Logic:
# Count how often each number appears.
# Push each (frequency, number) into a min heap. The smallest frequency is always on top.
# If the heap grows past k, pop the top. That's the weakest candidate, it can never be in the top k.
# After every number has been pushed, the heap holds the k most frequent. Return their numbers.
# Tracing [1,1,1,2,2,3], k=2: push (3,1), (2,2), (1,3) -> size 3 > 2, pop (1,3) -> left with 1 and 2.

#- Time: O(n log k)  up to n distinct values, each push/pop costs log k.
#- Space: O(n)  the count map, plus O(k) for the heap.

# 1st Solution Follow ups:
# Q: Why a MIN heap when we want the most frequent?
# A: It keeps the weakest of the current k on top, so evicting costs log k. A max heap of everything would cost n log n.
#
# Potential interview follow up- Top K Frequent Words (LC 692): ties are broken alphabetically?
# Yes. Sort by (-frequency, word), so higher counts come first and ties fall to the smaller word.
import heapq
from collections import Counter
from typing import List
class Solution:
    def topKFrequentWords(self, words: List[str], k: int) -> List[str]:
        # Time: O(n log k), Space: O(n)
        count = Counter(words)
        return [w for w, _ in heapq.nsmallest(k, count.items(), key=lambda x: (-x[1], x[0]))]  #smallest by (-freq, word) = most frequent, then alphabetical

#2nd Solution- Bucket Sort by Frequency
from collections import Counter
from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time: O(n), Space: O(n)
        count = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]  #index = a frequency, a number can appear at most n times
        for num, freq in count.items():
            buckets[freq].append(num)  #drop each number into the bucket for its frequency
        res = []
        for freq in range(len(buckets) - 1, 0, -1):  #highest frequency first
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:
                    return res

# 2nd Solution Logic:
# Count the numbers, then make n + 1 buckets where the bucket index is a frequency.
# Put each number into the bucket matching its frequency.
# Walk the buckets from the highest frequency down, collecting numbers until we have k.
# No sorting is needed because frequencies are small integers we can use as indexes.

#- Time: O(n)  counting, filling and scanning are each linear.
#- Space: O(n)  the counts and the buckets.

# 2nd Solution Follow ups:
# Q: When would you pick the heap over this?
# A: When k is tiny, the heap only stores k items, while the buckets always take O(n) space.


# ======================================================================================================
#6. Kth Largest Element in an Array (LC 215)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a number k, and we need to return the kth largest element in sorted order, not the kth distinct one."

#2. Clarifying questions
#May I reorder the input array? (Quickselect partitions it in place.)
#Does the data come as a stream I can't hold fully? (Then a size k heap is the right tool.)
#Is an average case O(n) acceptable, or do you need a guaranteed bound? (Quickselect is O(n) average but O(n^2) worst case.)

#3. Strategy/method, trade offs
#Pattern: Min heap of size k ("kth largest" signal).
#- Alternatives I considered: sorting and indexing, O(n log n). Quickselect, O(n) average with O(1) extra space.
#- I'm going with the size k min heap because the top of it is always the kth largest so far, O(n log k) and it works on streams.
#- Trade off: O(k) extra space, and quickselect is faster on average but has an O(n^2) worst case and mutates the array.

#4. Edge cases
#k = 1 -> the maximum.
#k = n -> the minimum.
#Duplicates -> counted separately, [3,3,3] with k=2 is 3.

#1st solution- Min Heap of Size k
import heapq
from typing import List
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Time: O(n log k), Space: O(k)
        heap = []  #min heap holding the k largest numbers seen so far
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:  #more than k kept, so drop the smallest of them
                heapq.heappop(heap)
        return heap[0]  #the smallest of the k largest = the kth largest

# 1st Solution Logic:
# Keep a min heap of the k largest numbers seen so far.
# Push each number. If the heap has more than k numbers, pop the smallest.
# After all numbers, the heap holds the k largest, and its top is the smallest of them, which is the kth largest.
# Tracing [3,2,1,5,6,4], k=2: the heap ends as [5,6] -> top is 5.

#- Time: O(n log k)  each push/pop costs log k.
#- Space: O(k)  the heap.

# 1st Solution Follow ups:
# Q: Why a min heap and not a max heap?
# A: With a min heap the top is the kth largest and the smallest gets evicted in log k. A max heap would need all n numbers.
#
# Potential interview follow up- Kth Largest Element in a Stream (LC 703): numbers keep arriving and I need the kth largest after each?
# Yes. Same size k min heap kept as a class, each add pushes, trims to k, and returns the top.
import heapq
from typing import List
class KthLargest:
    # add: O(log k), Space: O(k)
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:  #keep only the k largest
            heapq.heappop(self.heap)
        return self.heap[0]  #the kth largest so far

#2nd Solution- Quickselect (three way partition)
import random
from typing import List
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Time: O(n) average, O(n^2) worst case, Space: O(1)
        target = len(nums) - k  #the kth largest sits at this index once the array is sorted ascending
        l, r = 0, len(nums) - 1
        while True:
            pivot = nums[random.randint(l, r)]  #random pivot makes the worst case very unlikely
            lt, i, gt = l, l, r  #nums[l..lt-1] < pivot, nums[lt..i-1] == pivot, nums[gt+1..r] > pivot
            while i <= gt:
                if nums[i] < pivot:
                    nums[lt], nums[i] = nums[i], nums[lt]
                    lt += 1
                    i += 1
                elif nums[i] > pivot:
                    nums[gt], nums[i] = nums[i], nums[gt]
                    gt -= 1
                else:
                    i += 1
            if target < lt:  #target is in the "less than pivot" part
                r = lt - 1
            elif target > gt:  #target is in the "greater than pivot" part
                l = gt + 1
            else:  #target lands in the "equal to pivot" part, we're done
                return nums[target]

# 2nd Solution Logic:
# The kth largest is the element at index n - k once the array is sorted, so we only need that one position.
# Pick a random pivot and partition the range into three parts: smaller than the pivot, equal to it, bigger than it.
# If the target index falls in the equal part, the pivot is the answer.
# Otherwise it's in the smaller or bigger part, so repeat on just that part and ignore the rest.

#- Time: O(n) average  each round roughly halves the range, O(n^2) worst case with bad pivots.
#- Space: O(1)  partitions in place.

# 2nd Solution Follow ups:
# Q: Why three way partition and not the classic two way?
# A: With many duplicates the two way version can degrade to O(n^2), the equal part is removed in one go here.


# ======================================================================================================
#7. Minimum Sum of Squared Difference (LC 2333)
# ======================================================================================================

#1. Restate the problem
#"So we're given two arrays nums1 and nums2 and two budgets k1 and k2. In up to k1 steps we can change any element of nums1 by 1, and in up to k2 steps any element of nums2 by 1,
# and we need to return the minimum possible sum of (nums1[i] - nums2[i])^2."

#2. Clarifying questions
#Can the elements go negative after the changes? (It doesn't matter, only the differences count, so the budgets just reduce |difference|.)
#How large can k1 + k2 get? (If it's huge, stepping one at a time with a heap is too slow.)
#Do I return only the minimum sum, or also the modified arrays? (Only the sum, so I never need to rebuild them.)

#3. Strategy/method, trade offs
#Pattern: Greedy on the largest differences + sort (a "reduce the biggest first" signal, looks like a heap problem but needs arithmetic).
#- Alternatives I considered: a max heap that lowers the current largest difference by 1 each step, O(k log n), too slow when k is up to 10^9.
#- I'm going with sort + level down because every step lowers some |difference| by 1 (it doesn't matter which array), so k = k1 + k2, and I can lower a whole group of equal maximums at once with one multiplication.
#- Trade off: trickier to code than the heap (the leftover steps get spread over the group), but O(n log n) no matter how big k is.

#4. Edge cases
#k >= sum of all differences -> everything reaches 0, the answer is 0.
#All differences already 0 -> 0.
#Leftover steps that don't fill a whole level -> some of the group ends one lower than the rest.

#PSEUDOCODE
# FUNCTION minSumSquareDiff(nums1, nums2, k1, k2):
#     d = |nums1[i] - nums2[i]| for each i, sorted from largest to smallest
#     k = k1 + k2                                                  # every step lowers one difference by 1, in either array
#     IF sum(d) <= k: RETURN 0                                     # enough steps to zero everything
#     FOR i from 0:                                                # the first i + 1 differences are all at the same top level
#         next = d[i + 1] (or 0 if none)
#         cost = (i + 1) * (d[i] - next)                           # steps to lower that whole top group down to the next level
#         IF k >= cost: k -= cost                                  # we can afford it, the group merges with the next level
#         ELSE:                                                    # we can't reach the next level, spread the leftover steps
#             drop, rem = divmod(k, i + 1)
#             level = d[i] - drop                                  # everyone in the group goes down by drop
#             RETURN rem * (level - 1)^2 + (i + 1 - rem) * level^2 + sum of squares of d[i + 1:]   # rem of them go one lower

#1st solution- Sort, Then Lower the Top Level
from typing import List
class Solution:
    def minSumSquareDiff(self, nums1: List[int], nums2: List[int], k1: int, k2: int) -> int:
        # Time: O(n log n), Space: O(n)
        d = sorted((abs(a - b) for a, b in zip(nums1, nums2)), reverse=True)  #differences, biggest first
        k = k1 + k2  #each step lowers one difference by 1, in either array, so the budgets just add
        if sum(d) <= k:  #enough steps to bring every difference to 0
            return 0
        n = len(d)
        for i in range(n):
            nxt = d[i + 1] if i + 1 < n else 0  #the next lower level (0 after the last one)
            width = i + 1  #how many differences are currently tied at the top level
            cost = width * (d[i] - nxt)  #steps needed to lower all of them down to the next level
            if k >= cost:
                k -= cost  #we can afford it, so the top group now sits at nxt (and the loop treats it as part of the next group)
            else:
                drop, rem = divmod(k, width)  #spread the remaining steps evenly over the group
                level = d[i] - drop  #everyone in the group goes down by drop
                return rem * (level - 1) ** 2 + (width - rem) * level ** 2 + sum(x * x for x in d[i + 1:])  #rem of them go down one more

# 1st Solution Logic:
# Each step lowers one |difference| by 1, so the two budgets simply add up to k. To minimize the sum of squares, always lower the largest differences first.
# Sort the differences from biggest to smallest. The first i + 1 of them form the top group, all tied at the same level once we've lowered them.
# Lowering that whole group down to the next level costs width * gap steps. If we can afford that, pay it and keep going.
# If we can't, spread the leftover steps evenly: everyone drops by k // width, and k % width of them drop one more.
# Add up the squares of the group plus the untouched smaller differences.
# Tracing d = [5,3,1], k = 3: cost to lower 5 to 3 is 2, k = 1. Group of 2 at level 3, cost to reach 1 is 4 > 1 -> drop 0, rem 1 -> one at 2, one at 3 -> 4 + 9 + 1 = 14.

#- Time: O(n log n)  the sort, then one pass.
#- Space: O(n)  the sorted differences.

# 1st Solution Follow ups:
# Q: Why can I just add k1 and k2?
# A: Changing an element of either array by 1 moves the difference by 1, so which array I use doesn't matter, only the total number of steps.

#2nd Solution- Max Heap Simulation (correct but too slow for big k)
import heapq
from typing import List
class Solution:
    def minSumSquareDiff(self, nums1: List[int], nums2: List[int], k1: int, k2: int) -> int:
        # Time: O(k log n), Space: O(n)
        heap = [-abs(a - b) for a, b in zip(nums1, nums2)]  #max heap through negation
        heapq.heapify(heap)
        for _ in range(k1 + k2):
            top = -heap[0]  #the current largest difference
            if top == 0:  #everything is already 0
                break
            heapq.heapreplace(heap, -(top - 1))  #lower the largest by 1
        return sum(x * x for x in heap)

# 2nd Solution Logic:
# Put all the differences in a max heap.
# For each of the k = k1 + k2 steps, take the largest difference and lower it by 1, then put it back.
# Stop early if the largest is already 0. Then add up the squares.

#- Time: O(k log n)  fine for small k, too slow when k reaches 10^9.
#- Space: O(n)  the heap.

# 2nd Solution Follow ups:
# Q: Why show this if it's too slow?
# A: It's the obvious greedy and a good way to explain WHY lowering the largest first is right, then I speed it up by lowering whole levels at once.


# ======================================================================================================
#8. Concatenation of Array (LC 1929)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array nums of length n, and we need to return an array ans of length 2n where ans[i] and ans[i + n] both equal nums[i],
# which is just nums stuck together with itself."

#2. Clarifying questions
#Should I return a new array, or extend nums in place? (A new one leaves the input untouched.)
#Are the elements plain values, or could they be lists/objects? (Copying references vs values would matter then.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit one of my main patterns, classifying it as array construction / index math (ans[i] and ans[i + n] come from nums[i]).
#- Alternatives I considered: nums + nums, the built in one liner. Appending nums twice in two loops.
#- I'm going with the preallocated array and index math because one pass fills both halves and it shows the i and i + n relationship.
#- Trade off: O(n) extra space for the output (unavoidable), and nums + nums is shorter but hides the indexing.

#4. Edge cases
#Single element [5] -> [5,5].
#The output is always exactly twice as long as the input.
#Duplicate values -> no special handling, we copy by position.

#1st solution- Preallocate and Fill Both Halves
from typing import List
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n) for the output
        n = len(nums)
        ans = [0] * (2 * n)  #the output is exactly twice as long
        for i in range(n):
            ans[i] = ans[i + n] = nums[i]  #nums[i] lands in the first half AND the second half
        return ans

# 1st Solution Logic:
# Make an output array of size 2n filled with placeholders.
# For each index i from 0 to n - 1, write nums[i] into ans[i] and also into ans[i + n].
# After one pass both halves hold a copy of nums.
# Tracing [1,2,1]: i=0 -> ans[0]=ans[3]=1. i=1 -> ans[1]=ans[4]=2. i=2 -> ans[2]=ans[5]=1 -> [1,2,1,1,2,1].

#- Time: O(n)  one pass.
#- Space: O(n)  the output.

# 1st Solution Follow ups:
# Q: Why write both positions in the same loop?
# A: One pass over the input fills both halves, instead of two separate loops.
#
# Potential interview follow up- What if I have to extend nums itself instead of returning a new array?
# Yes. In Python, nums.extend(nums) (or nums += nums) appends a copy of the original contents. It still needs O(n) extra memory underneath.
from typing import List
class Solution:
    def getConcatenationInPlace(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n) underneath
        nums.extend(nums)  #appends the original elements to the end of the same list
        return nums

#2nd Solution- List Concatenation
from typing import List
class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        return nums + nums  #+ on two lists builds a new list with all of nums followed by all of nums

# 2nd Solution Logic:
# The + operator joins two lists into a new list.
# nums + nums is the original followed by the original again, which is exactly the answer.

#- Time: O(n)  copying 2n elements.
#- Space: O(n)  the new list.

# 2nd Solution Follow ups:
# Q: Which would you submit?
# A: This one, it's the clearest. I'd mention the index version if they want to see the i and i + n relationship.


# ======================================================================================================
#9. Sum of Squares of Special Elements (LC 2778)
# ======================================================================================================

#1. Restate the problem
#"So we're given a 1 indexed array nums of length n, and an element nums[i] is special if i divides n, and we need to return the sum of the squares of all the special elements."

#2. Clarifying questions
#How large can n get? (If it's huge, I only need to check divisors up to sqrt(n) instead of looping over every index.)
#Could the squares overflow a 32 bit int? (Python doesn't care, Java would need a long.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit one of my main patterns, classifying it as math / divisibility check (simulation).
#- Alternatives I considered: looping every index and testing n % i == 0, O(n). Enumerating divisors up to sqrt(n) and using the paired divisor n // i, O(sqrt n).
#- I'm going with the simple loop because n is small and it's obviously correct, and I remember to use nums[i - 1] since the problem is 1 indexed.
#- Trade off: O(n) instead of O(sqrt n), and the sqrt version is easy to get wrong for perfect squares where i == n // i.

#4. Edge cases
#Index 1 and index n always divide n, so nums[0] and nums[n - 1] are always special.
#n = 1 -> only one element, and it's special.
#Perfect square n -> the middle divisor must be counted once, not twice (matters in the sqrt version).

#1st solution- Loop Over Every Index
from typing import List
class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        n = len(nums)
        total = 0
        for i in range(1, n + 1):  #1 indexed positions
            if n % i == 0:  #i divides n, so the element at position i is special
                total += nums[i - 1] ** 2  #nums is 0 indexed, so position i is nums[i - 1]
        return total

# 1st Solution Logic:
# Let n be the length. Loop i from 1 to n, because the problem counts positions from 1.
# If n % i == 0, position i is special.
# Add the square of the element at that position, which is nums[i - 1] in Python.
# Return the total.
# Tracing [1,2,3,4], n=4: i=1, 2, 4 divide 4 -> 1^2 + 2^2 + 4^2 = 21.

#- Time: O(n)  one pass.
#- Space: O(1)  one variable.

# 1st Solution Follow ups:
# Q: Why nums[i - 1] and not nums[i]?
# A: The problem is 1 indexed, so position i lives at index i - 1.
#
# Potential interview follow up- Can you do better than O(n)?
# Yes. Divisors come in pairs (i, n // i), so I only loop i up to sqrt(n), and handle both of each pair (once if they're equal). That's the 2nd solution.

#2nd Solution- Divisors up to sqrt(n)
from math import isqrt
from typing import List
class Solution:
    def sumOfSquares(self, nums: List[int]) -> int:
        # Time: O(sqrt n), Space: O(1)
        n = len(nums)
        total = 0
        for i in range(1, isqrt(n) + 1):  #only need divisors up to sqrt(n)
            if n % i == 0:
                total += nums[i - 1] ** 2  #i is a divisor
                j = n // i  #its pair is also a divisor
                if j != i:  #don't count the middle divisor of a perfect square twice
                    total += nums[j - 1] ** 2
        return total

# 2nd Solution Logic:
# Every divisor i of n has a partner n // i, so we only need to look for i up to sqrt(n).
# For each such i that divides n, add the square at position i.
# Also add the square at position n // i, unless it's the same position (a perfect square), so it isn't counted twice.

#- Time: O(sqrt n)  the loop only goes up to sqrt(n).
#- Space: O(1)  one variable.

# 2nd Solution Follow ups:
# Q: Why check j != i?
# A: For n = 16 the divisor 4 pairs with itself, and counting it twice would give the wrong sum.


# ======================================================================================================
#10. Minimum Insertions to Balance a Parentheses String (LC 1541)
# ======================================================================================================

#1. Restate the problem
#"So we're given a string of '(' and ')', where every '(' must be closed by TWO consecutive ')', and we need the minimum number of characters to insert to make it balanced."

#2. Clarifying questions
#Do I only return the count, or also the fixed string? (Only the count lets me use a counter instead of building the string.)
#Could the string be very long? (A counter keeps it O(1) space, a stack would be O(n).)
#How do I read ")))" , as "))" then ")", reading pairs from the left? (Yes, pairs are taken greedily from the left, which the counter handles.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit one of my main patterns exactly, classifying it as greedy counter (the parentheses-matching family, but with a counter instead of a stack).
#- Alternatives I considered: a stack of open '(' with a look ahead for the second ')', O(n) space. Two passes counting unmatched characters.
#- I'm going with one counter for how many ')' are still owed, because each '(' adds 2 and each ')' pays 1, so a single pass gives O(n) time and O(1) space.
#- Trade off: the odd leftover and the negative cases are easy to get wrong, and a stack version is easier to reason about but costs O(n) space.

#4. Edge cases
#Only '(' like "(((" -> each needs two ')' inserted at the end, 6.
#A ')' with no '(' waiting -> insert a '('. That inserted '(' still needs one more ')'.
#A '(' followed by a single ')' then another '(' like "()(" -> insert one ')' to complete the first pair.

#PSEUDOCODE
# FUNCTION minInsertions(s):
#     need = 0                                                     # how many ')' are still owed to the '(' we've seen
#     inserted = 0                                                 # characters we had to add
#     FOR each c in s:
#         IF c == '(':
#             IF need is odd:                                      # the previous '(' only got one ')', it's incomplete
#                 inserted += 1, need -= 1                         # insert one ')' to finish it before this new '('
#             need += 2                                            # this '(' needs two ')'
#         ELSE:                                                    # c == ')'
#             need -= 1                                            # pays off one owed ')'
#             IF need < 0:                                         # a ')' with no '(' waiting for it
#                 inserted += 1, need += 2                         # insert a '(', which itself is still owed one more ')'
#     RETURN inserted + need                                       # anything still owed must be inserted at the end

#1st solution- Greedy Counter of Owed ')'
class Solution:
    def minInsertions(self, s: str) -> int:
        # Time: O(n), Space: O(1)
        need = 0  #how many ')' are still owed to the '(' we've seen so far
        inserted = 0  #how many characters we had to insert
        for c in s:
            if c == "(":
                if need % 2 == 1:  #odd means the previous '(' only received one ')', so it's incomplete
                    inserted += 1  #insert a ')' to complete it
                    need -= 1
                need += 2  #this '(' needs two ')'
            else:
                need -= 1  #this ')' pays off one owed ')'
                if need < 0:  #nobody was waiting for it
                    inserted += 1  #insert a '(' for it
                    need += 2  #that '(' needs two ')', and this one is one of them, so one is still owed (need goes from -1 to 1)
        return inserted + need  #anything still owed gets inserted at the end

# 1st Solution Logic:
# Keep need = the number of ')' still owed to the '(' we've seen, and inserted = characters we've added.
# On '(': if need is odd, the previous '(' got only one ')', so insert one ')' to complete it. Then this '(' adds 2 to need.
# On ')': it pays off one owed ')', so need drops by 1. If need goes below 0, no '(' was waiting, so insert a '(' and add 2 to need.
# At the end, whatever is still owed has to be inserted as ')'.
# Tracing "(()))": '(' need 2, '(' need 4, ')' 3, ')' 2, ')' 1 -> inserted 0 + need 1 = 1.

#- Time: O(n)  one pass.
#- Space: O(1)  two counters.

# 1st Solution Follow ups:
# Q: Why does an odd need mean the previous '(' is incomplete?
# A: Each '(' owes exactly two. If we reach a new '(' with an odd amount owed, the last one was paid only once, so it's missing one ')'.

#2nd Solution- Pair Scan with an Open Count
class Solution:
    def minInsertions(self, s: str) -> int:
        # Time: O(n), Space: O(1)
        res = open_count = 0  #open_count = '(' waiting for their pair of ')'
        i, n = 0, len(s)
        while i < n:
            if s[i] == "(":
                open_count += 1  #a new '(' now waits for two ')'
                i += 1
            else:
                if i + 1 < n and s[i + 1] == ")":  #two ')' in a row form a complete closing pair
                    i += 2
                else:  #a lone ')', insert one more ')' to make the pair
                    res += 1
                    i += 1
                if open_count > 0:
                    open_count -= 1  #the pair closes one waiting '('
                else:
                    res += 1  #nothing was waiting, insert a '(' for it
        return res + 2 * open_count  #each leftover '(' needs two ')' inserted

# 2nd Solution Logic:
# Walk the string. Count each '(' as open.
# On a ')', look at the next character. If it's also ')', take both as one closing pair. If not, insert one ')' to make the pair.
# That pair closes one open '('. If none was open, insert a '(' for it.
# At the end, each '(' still open needs two ')' inserted.

#- Time: O(n)  one pass.
#- Space: O(1)  two counters.

# 2nd Solution Follow ups:
# Q: Which version is easier to explain?
# A: This one, it reads the string left to right as it's written. The first one is a bit shorter once you trust the counter.


# ======================================================================================================
#11. Customer Who Visited but Did Not Make Any Transactions (SQL, LC 1581)
# ======================================================================================================

#1. Restate the problem
#"So we have a Visits table (visit_id, customer_id) and a Transactions table (transaction_id, visit_id, amount), and we need, for every customer who visited without
# making any transaction, how many such visits they had."

#2. Clarifying questions
#Can Transactions.visit_id ever be NULL? (With NOT IN, a single NULL in the subquery makes the whole condition return nothing.)
#Is the table large enough that the join strategy matters? (A LEFT JOIN anti join is usually the safest for the optimizer.)
#Do I need to include customers with zero such visits? (No, only customers who have at least one visit with no transaction.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit my main patterns (it's SQL), classifying it as an anti join (keep rows from Visits that have NO match in Transactions) + GROUP BY.
#- Alternatives I considered: WHERE visit_id NOT IN (SELECT ...), and NOT EXISTS with a correlated subquery.
#- I'm going with LEFT JOIN ... WHERE t.visit_id IS NULL because it's safe with NULLs and reads as "visits with no matching transaction".
#- Trade off: NOT IN is the shortest to read but breaks if Transactions.visit_id contains a NULL.

#4. Edge cases
#A visit with several transactions -> it has a match, so it's excluded (and not counted multiple times).
#A customer with only visits that had transactions -> doesn't appear in the result.
#Result order doesn't matter.

#1st solution- LEFT JOIN Anti Join
SQL_1581_LEFT_JOIN = """
SELECT v.customer_id, COUNT(*) AS count_no_trans
FROM Visits v
LEFT JOIN Transactions t ON v.visit_id = t.visit_id
WHERE t.visit_id IS NULL
GROUP BY v.customer_id;
"""

# 1st Solution Logic:
# LEFT JOIN keeps every visit, and fills the transaction columns with NULL when the visit has no transaction.
# WHERE t.visit_id IS NULL keeps only those visits with no transaction.
# GROUP BY customer_id and COUNT(*) gives how many such visits each customer had.

# 1st Solution Follow ups:
# Q: Why does a visit with 3 transactions not get counted?
# A: It joins to 3 rows that all have a non NULL t.visit_id, so the WHERE filter removes all of them.

#2nd Solution- NOT IN Subquery
SQL_1581_NOT_IN = """
SELECT customer_id, COUNT(*) AS count_no_trans
FROM Visits
WHERE visit_id NOT IN (SELECT visit_id FROM Transactions)
GROUP BY customer_id;
"""

# 2nd Solution Logic:
# The subquery lists every visit_id that has at least one transaction.
# WHERE visit_id NOT IN (...) keeps the visits that aren't in that list.
# GROUP BY customer_id and COUNT(*) gives the number of those visits per customer.

# 2nd Solution Follow ups:
# Q: What's the risk with NOT IN?
# A: If the subquery returns a NULL, NOT IN evaluates to unknown for every row and returns nothing, NOT EXISTS or the LEFT JOIN avoid that.


# ======================================================================================================
#12. Longest Common Prefix (LC 14)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of strings, and we need to return the longest prefix that every string starts with, or an empty string if there isn't one."

#2. Clarifying questions
#May I sort or modify the list? (The sort first and last version reorders it.)
#Will I be asked this for the same words many times? (Then I'd build a trie once.)
#Do the strings usually share a long prefix, or differ early? (A vertical scan stops at the first mismatching column, so differing early is fast.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit my main patterns, classifying it as a vertical scan (compare the strings column by column).
#- Alternatives I considered: horizontal scan, shrinking the prefix against each string in turn. Sort and compare only the first and last strings. A trie, or binary search on the prefix length.
#- I'm going with the vertical scan because it stops at the first column where any string differs, O(S) in the worst case with O(1) extra space.
#- Trade off: worst case it touches every character (S = total characters), and sorting is shorter to write but costs O(n log n * m).

#4. Edge cases
#Empty list -> "". A list with an empty string -> "".
#Single string -> the string itself.
#No common first letter -> "".
#One string is a prefix of the others ["ab","abc"] -> stop at the end of the shortest string.

#PSEUDOCODE
# FUNCTION longestCommonPrefix(strs):
#     IF strs is empty: RETURN ""
#     FOR each column i, with ch = strs[0][i]:
#         FOR each other string s in strs:
#             IF i == len(s) OR s[i] != ch:                        # s is too short, or has a different letter in this column
#                 RETURN strs[0][:i]                               # the prefix is everything before this column
#     RETURN strs[0]                                               # every column matched, the whole first string is the prefix

#1st solution- Vertical Scan
from typing import List
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # Time: O(S) total characters, Space: O(1)
        if not strs:
            return ""
        for i, ch in enumerate(strs[0]):  #go column by column using the first string as the reference
            for s in strs[1:]:
                if i == len(s) or s[i] != ch:  #another string is too short, or has a different letter in this column
                    return strs[0][:i]  #the common prefix is everything before this column
        return strs[0]  #every column matched, so the first string is the prefix (it was the shortest)

# 1st Solution Logic:
# Use the first string as the reference. For each column i, take its letter.
# Check that letter against column i of every other string.
# If another string is too short or has a different letter, stop and return the first string up to (not including) column i.
# If we get through every column without a mismatch, the whole first string is the prefix.
# Tracing ["flower","flow","flight"]: column 0 'f' ok, column 1 'l' ok, column 2 'o' vs 'i' in "flight" -> return "fl".

#- Time: O(S)  S = total characters, at worst every character is compared once.
#- Space: O(1)  no extra structures.

# 1st Solution Follow ups:
# Q: Why check i == len(s) before s[i]?
# A: A shorter string has no letter at column i, and reading s[i] would go out of range.
#
# Potential interview follow up- What if I have to answer this for many different word lists built from the same dictionary?
# Yes. Build a trie of the words. The longest common prefix is the path from the root while each node has exactly one child and isn't the end of a word.
from typing import List
class Solution:
    def longestCommonPrefixTrie(self, strs: List[str]) -> str:
        # Time: O(S) to build and walk, Space: O(S)
        root = {}  #each node is a dict: letter -> child node, "$" marks the end of a word
        for word in strs:
            node = root
            for ch in word:
                node = node.setdefault(ch, {})
            node["$"] = True
        prefix, node = [], root
        while len(node) == 1 and "$" not in node:  #exactly one way forward, and no word ends here
            ch = next(iter(node))
            prefix.append(ch)
            node = node[ch]
        return "".join(prefix)

#2nd Solution- Sort and Compare First and Last
from typing import List
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        # Time: O(n log n * m), Space: O(1) extra
        strs = sorted(strs)  #alphabetical order puts the two most different strings at the ends
        a, b = strs[0], strs[-1]
        i = 0
        while i < len(a) and i < len(b) and a[i] == b[i]:  #compare only the first and last
            i += 1
        return a[:i]

# 2nd Solution Logic:
# Sort the strings alphabetically.
# The first and last strings are the most different ones, so whatever prefix they share, every string between them shares too.
# Compare those two letter by letter until they differ, and return what matched.

#- Time: O(n log n * m)  the sort compares strings of length up to m.
#- Space: O(1)  extra, apart from the sorted copy.

# 2nd Solution Follow ups:
# Q: Why is checking only the first and last enough?
# A: In sorted order, every string between them starts with the prefix those two share.


# ======================================================================================================
#13. Find All Numbers Disappeared in an Array (LC 448)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of n integers where every value is between 1 and n, some appear twice and some are missing, and we need to return all the numbers in 1..n that don't appear."

#2. Clarifying questions
#May I modify the input array? (The O(1) space approach marks values by negating, which changes it.)
#Does the order of the returned list matter? (Both solutions return it in increasing order.)
#Is O(1) extra space required, not counting the output? (That decides between the set and the in place marking.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit my main patterns exactly, classifying it as hash set / "use the array itself as the hash table" (values are in 1..n, so each value maps to an index).
#- Alternatives I considered: sorting and scanning for gaps, O(n log n). A set of seen values, O(n) space. Marking visited values by negating nums[value - 1], O(1) extra space.
#- I'm going with the set first because it's the simplest correct answer, then the in place marking if they ask for O(1) space.
#- Trade off: the set costs O(n) space, and the marking version mutates the input and needs abs() when reading values.

#4. Edge cases
#No numbers missing (a permutation) -> empty list.
#All the same value like [1,1,1] -> 2 and 3 are missing.
#Single element [1] -> nothing missing.

#1st solution- Hash Set
from typing import List
class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        seen = set(nums)  #every value that appears at least once
        return [i for i in range(1, len(nums) + 1) if i not in seen]  #anything in 1..n that isn't in seen is missing

# 1st Solution Logic:
# Put every number into a set.
# Go through 1..n. Any number that isn't in the set is missing, so collect it.
# Tracing [4,3,2,7,8,2,3,1]: seen = {1,2,3,4,7,8} -> missing 5 and 6.

#- Time: O(n)  building the set and scanning 1..n.
#- Space: O(n)  the set (plus the output).

# 1st Solution Follow ups:
# Q: Why is this not the "no extra space" answer?
# A: The set holds up to n values. The second solution reuses the input array instead.
#
# Potential interview follow up- Find All Duplicates in an Array (LC 442): which values appear twice, in O(1) extra space?
# Yes. Same negation trick: when I reach a value whose slot is already negative, it's been seen before, so it's a duplicate.
from typing import List
class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(1) extra
        res = []
        for num in nums:
            idx = abs(num) - 1  #the slot that value num owns
            if nums[idx] < 0:  #already marked, so this value was seen before
                res.append(abs(num))
            else:
                nums[idx] = -nums[idx]  #mark "value idx + 1 has been seen"
        return res

#2nd Solution- In Place Marking (negate the slot of each value)
from typing import List
class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(1) extra (mutates nums)
        for num in nums:
            idx = abs(num) - 1  #value num "owns" index num - 1, abs because that slot may already be negated
            if nums[idx] > 0:
                nums[idx] = -nums[idx]  #flip it negative to mark "this value appeared"
        return [i + 1 for i, v in enumerate(nums) if v > 0]  #a slot that stayed positive means the value i + 1 never appeared

# 2nd Solution Logic:
# Every value v in 1..n owns the slot at index v - 1. Use the sign of that slot as a "seen" flag.
# For each number, flip the sign of its slot to negative (if it isn't already), using abs() since earlier flips may have changed the number.
# After the pass, any slot that is still positive was never flipped, so its value (index + 1) never appeared.

#- Time: O(n)  two linear passes.
#- Space: O(1)  no extra structures, but it changes the input.

# 2nd Solution Follow ups:
# Q: Why abs(num) when reading a value?
# A: An earlier step may have flipped that position negative, but its original value is the absolute value.


# ======================================================================================================
#14. Length of Last Word (LC 58)
# ======================================================================================================

#1. Restate the problem
#"So we're given a string of words and spaces, and we need to return the length of the last word, where a word is a run of non space characters."

#2. Clarifying questions
#Can the string end with spaces? (If yes, I have to skip them first before counting the word.)
#Should other whitespace like tabs count as separators? (By default only the ' ' character does.)
#Is it fine to use split(), or should I avoid the O(n) extra space? (Scanning from the end uses O(1).)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit my main patterns, classifying it as a reverse scan (walk from the end, like two pointers that start at the right).
#- Alternatives I considered: s.split()[-1] and take its length, O(n) space. s.rstrip() then rfind(' ') to locate the last space.
#- I'm going with the reverse scan because the last word is at the end, so I stop as soon as I finish it, O(n) time worst case and O(1) space.
#- Trade off: more lines than split(), which is a one liner but builds a list of every word.

#4. Edge cases
#Trailing spaces "fly me   to   the moon  " -> skip them first, answer is 4.
#A single word -> its length.
#Leading spaces only affect the answer if the last word is the only word.

#PSEUDOCODE
# FUNCTION lengthOfLastWord(s):
#     i = len(s) - 1
#     WHILE i >= 0 AND s[i] == ' ': i -= 1                         # skip trailing spaces
#     end = i                                                      # the last character of the last word
#     WHILE i >= 0 AND s[i] != ' ': i -= 1                         # walk back over the word
#     RETURN end - i                                               # i now sits just before the word, so the length is end - i

#1st solution- Reverse Scan
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # Time: O(n), Space: O(1)
        i = len(s) - 1
        while i >= 0 and s[i] == " ":  #skip any trailing spaces
            i -= 1
        end = i  #index of the last character of the last word
        while i >= 0 and s[i] != " ":  #walk backwards over the word
            i -= 1
        return end - i  #i is the space before the word (or -1), so the word's length is end - i

# 1st Solution Logic:
# Start a pointer i at the last character.
# Move i left while it points at a space, that skips the trailing spaces. Remember this spot as end, the last letter of the last word.
# Move i left again until it hits a space or goes before the start. That walks back over the word.
# The word's length is end - i, because i now points just before the word.
# Tracing "Hello World  ": skip 2 spaces, end=10 ('d'), walk back to the space at 5 -> 10 - 5 = 5.

#- Time: O(n)  at worst the whole string, usually just the last word and trailing spaces.
#- Space: O(1)  two indexes.

# 1st Solution Follow ups:
# Q: Why return end - i and not end - i + 1?
# A: i ends one position before the word starts, so the count of letters between i and end is end - i.

#2nd Solution- split()
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # Time: O(n), Space: O(n)
        return len(s.split()[-1])  #split() with no argument drops the extra spaces, so the last item is the last word

# 2nd Solution Logic:
# split() with no argument breaks the string into words and ignores extra spaces.
# Take the last word with [-1] and return its length.

#- Time: O(n)  split reads the whole string.
#- Space: O(n)  the list of words.

# 2nd Solution Follow ups:
# Q: When would you use this?
# A: When clarity matters more than memory. The problem guarantees at least one word, so [-1] is safe.


# ======================================================================================================
#15. Roman to Integer (LC 13)
# ======================================================================================================

#1. Restate the problem
#"So we're given a Roman numeral string, and we need to convert it to an integer, where a smaller symbol before a bigger one means subtract, like IV is 4."

#2. Clarifying questions
#Is the input always a valid Roman numeral? (Then I don't have to validate it, I can just use the subtraction rule.)
#Is the range limited to 1..3999? (That's what the symbols I, V, X, L, C, D, M cover.)
#Will I be asked to go the other direction too? (Integer to Roman, see the follow up.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit my main patterns, classifying it as a hash map lookup + one pass with a subtraction rule ("smaller before bigger means subtract").
#- Alternatives I considered: replacing the six subtractive pairs (IV, IX, XL, ...) with additive forms and then summing. Scanning right to left.
#- I'm going with the left to right scan with a look ahead because each symbol is looked at once, O(n) time and O(1) space.
#- Trade off: relies on the input being valid, and the replace approach is easier to explain but makes extra passes over the string.

#4. Edge cases
#Subtractive pairs "IV", "IX", "XL", "XC", "CD", "CM" -> subtract the smaller one.
#Single symbol -> its value.
#Repeated symbols "III" -> add each one.

#1st solution- Left to Right with Look Ahead
class Solution:
    def romanToInt(self, s: str) -> int:
        # Time: O(n), Space: O(1)
        vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}  #symbol -> value
        total = 0
        for i in range(len(s)):
            if i + 1 < len(s) and vals[s[i]] < vals[s[i + 1]]:  #a smaller symbol right before a bigger one
                total -= vals[s[i]]  #so it's subtracted, like the I in IV
            else:
                total += vals[s[i]]
        return total

# 1st Solution Logic:
# Make a map from each symbol to its value.
# Go left to right. For each symbol, look at the next one.
# If the current value is smaller than the next, it's a subtractive symbol, so subtract it. Otherwise add it.
# Tracing "MCMXCIV": M +1000, C (< M) -100, M +1000, X (< C) -10, C +100, I (< V) -1, V +5 -> 1994.

#- Time: O(n)  one pass.
#- Space: O(1)  a fixed 7 entry map.

# 1st Solution Follow ups:
# Q: Why check i + 1 < len(s)?
# A: The last symbol has no next one, and it can only be added.
#
# Potential interview follow up- Integer to Roman (LC 12)?
# Yes. Go through the values from biggest to smallest, including the subtractive ones (900, 400, 90, 40, 9, 4), and take as many of each as fit.
class Solution:
    def intToRoman(self, num: int) -> str:
        # Time: O(1) for the bounded range, Space: O(1)
        table = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"),
                 (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
        res = []
        for value, symbol in table:  #biggest first, the subtractive pairs are in the table so they get picked greedily
            count, num = divmod(num, value)  #how many of this value fit, and what's left
            res.append(symbol * count)
        return "".join(res)

#2nd Solution- Right to Left
class Solution:
    def romanToInt(self, s: str) -> int:
        # Time: O(n), Space: O(1)
        vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total, prev = 0, 0  #prev = the value of the symbol to the right
        for ch in reversed(s):
            v = vals[ch]
            if v < prev:  #smaller than the symbol on its right, so subtract
                total -= v
            else:
                total += v
            prev = v
        return total

# 2nd Solution Logic:
# Go from the right end to the left, remembering the value of the symbol we just passed (prev).
# If the current symbol is smaller than prev, it's subtractive, so subtract it. Otherwise add it.
# Then update prev. No look ahead or bounds check is needed.

#- Time: O(n)  one pass.
#- Space: O(1)  the map.

# 2nd Solution Follow ups:
# Q: Why can this version skip the bounds check?
# A: Going right to left, the symbol to compare against is the one we just handled, and prev starts at 0.


# ======================================================================================================
#16. String to Integer (atoi) (LC 8)
# ======================================================================================================

#1. Restate the problem
#"So we're given a string, and we need to convert it to a 32 bit signed integer by skipping leading spaces, reading an optional sign, reading digits until a non digit,
# and clamping the result to the 32 bit range."

#2. Clarifying questions
#Should I clamp on overflow, or return 0 / raise? (Clamp to 2^31 - 1 or -2^31.)
#Is the only whitespace I skip the ' ' character, or tabs and newlines too? (By default just the space.)
#What if there's a sign but no digits, like "+" or "-"? (That's 0, since no digits were read.)

#3. Strategy/method, trade offs
#Pattern: Doesn't fit my main patterns, classifying it as single pass parsing / a small state machine (whitespace -> sign -> digits -> clamp).
#- Alternatives I considered: a regex like ^ *[+-]?[0-9]+ then clamp. A table driven DFA with explicit states.
#- I'm going with the manual pass because there's no regex needed, I can check overflow before multiplying, and it's O(n) time with O(1) space.
#- Trade off: more lines and edge cases than the regex version, which is short but hides the parsing rules.

#4. Edge cases
#Leading spaces and a sign "   -042" -> -42.
#Stops at the first non digit "1337c0d3" -> 1337.
#Overflow "-91283472332" -> -2147483648 and "21474836480" -> 2147483647.
#No digits "words and 987" or "+-12" -> 0.

#PSEUDOCODE
# FUNCTION myAtoi(s):
#     i = 0; skip spaces                                           # leading whitespace is ignored
#     sign = +1; IF s[i] is '+' or '-': record the sign, i += 1    # optional sign, only ONE is allowed
#     num = 0
#     WHILE i < len(s) AND s[i] is a digit:
#         d = digit value of s[i]
#         IF num > (MAX - d) // 10: RETURN MAX if sign is + else MIN     # num * 10 + d would go over, check BEFORE multiplying
#         num = num * 10 + d, i += 1
#     RETURN sign * num

#1st solution- Manual Single Pass
class Solution:
    def myAtoi(self, s: str) -> int:
        # Time: O(n), Space: O(1)
        INT_MAX, INT_MIN = 2 ** 31 - 1, -(2 ** 31)
        i, n = 0, len(s)
        while i < n and s[i] == " ":  #skip leading spaces
            i += 1
        sign = 1
        if i < n and s[i] in "+-":  #optional sign
            sign = -1 if s[i] == "-" else 1
            i += 1
        num = 0
        while i < n and "0" <= s[i] <= "9":  #read digits until anything else
            d = ord(s[i]) - ord("0")
            if num > (INT_MAX - d) // 10:  #num * 10 + d would exceed INT_MAX, so clamp (negative magnitude of 2^31 clamps to INT_MIN too)
                return INT_MAX if sign == 1 else INT_MIN
            num = num * 10 + d
            i += 1
        return sign * num

# 1st Solution Logic:
# Move i past any leading spaces.
# If the next character is '+' or '-', remember the sign and move past it. Only one sign is read.
# Then read digits one at a time: num = num * 10 + digit. Stop at the first non digit or the end.
# Before each multiply, check whether num * 10 + digit would pass 2^31 - 1. If so, return the clamped value for that sign.
# Return sign * num. If no digits were read, num is still 0.
# Tracing "  -42x": skip spaces, sign -, digits 4 then 2 -> 42, stop at 'x' -> -42.

#- Time: O(n)  one pass.
#- Space: O(1)  a few variables.

# 1st Solution Follow ups:
# Q: Why check overflow before multiplying?
# A: In languages with fixed width ints the overflow would already have happened. In Python it would still work, but this keeps the logic the same everywhere.
#
# Potential interview follow up- What about the regex version, and what would I watch out for?
# Yes. Match ^ *[+-]?[0-9]+ from the start, convert it, and clamp. Use [0-9], not \d, because \d also matches non ASCII digits in Python.

#2nd Solution- Regex
import re
class Solution:
    def myAtoi(self, s: str) -> int:
        # Time: O(n), Space: O(n) for the matched text
        m = re.match(r"^ *([+-]?[0-9]+)", s)  #optional spaces, optional sign, then at least one digit, anchored at the start
        if not m:
            return 0  #no number at the start of the string
        num = int(m.group(1))
        return max(-(2 ** 31), min(num, 2 ** 31 - 1))  #clamp into the 32 bit signed range

# 2nd Solution Logic:
# Use a regex that matches leading spaces, an optional sign, and one or more digits, only at the start of the string.
# If it doesn't match, there's no number, return 0.
# Otherwise convert the matched text to an int and clamp it into [-2^31, 2^31 - 1].

#- Time: O(n)  the match and the conversion.
#- Space: O(n)  the matched digits.

# 2nd Solution Follow ups:
# Q: Why [0-9] instead of \d?
# A: \d also matches digits from other scripts in Python, and the problem only means ASCII digits.


# ======================================================================================================
#17. String Compression (LC 443)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of characters, and we need to compress it in place by replacing each run of repeated characters with the character followed by the run length
# (only if the run is longer than 1), and return the new length of the array."

#2. Clarifying questions
#How should a run length of 10 or more be written? (As separate characters, so 12 becomes '1','2'.)
#Does anything past the returned length matter? (No, only the first k characters are checked.)
#Can I use extra space for a helper list? (If yes, build the answer and copy it back, if not it has to be in place.)

#3. Strategy/method, trade offs
#Pattern: Same direction two pointers, read and write (the "compress / rewrite in place" signal), plus counting each group.
#- Alternatives I considered: building a new list with itertools.groupby and copying it back over chars, O(n) extra space.
#- I'm going with read / write pointers because read scans each group while write overwrites the front, which is O(n) time and O(1) space.
#- Trade off: more bookkeeping (writing the digits of the count), and it overwrites the array, and the compressed form is never longer than the original so write never passes read.

#4. Edge cases
#Single character ["a"] -> stays ["a"], length 1 (no count for a run of 1).
#A run of 12 -> written as 'a','1','2'.
#All different characters -> unchanged.

#PSEUDOCODE
# FUNCTION compress(chars):
#     write = 0, read = 0
#     WHILE read < len(chars):
#         ch = chars[read], start = read
#         WHILE read < len(chars) AND chars[read] == ch: read += 1      # read moves to the end of this run
#         count = read - start                                           # length of the run
#         chars[write] = ch, write += 1                                  # write the character
#         IF count > 1: write each digit of count into chars, moving write # runs of 1 get no number
#     RETURN write                                                       # the new length

#1st solution- Read / Write Pointers
from typing import List
class Solution:
    def compress(self, chars: List[str]) -> int:
        # Time: O(n), Space: O(1)
        write = read = 0  #read scans the original, write marks where the next compressed character goes
        while read < len(chars):
            ch, start = chars[read], read  #the run starts here
            while read < len(chars) and chars[read] == ch:  #move read to the end of the run
                read += 1
            count = read - start  #length of the run
            chars[write] = ch  #write the character
            write += 1
            if count > 1:  #a run of 1 gets no number
                for digit in str(count):  #a count like 12 is written as '1','2'
                    chars[write] = digit
                    write += 1
        return write  #the new length

# 1st Solution Logic:
# Use two pointers: read walks through the original array, write marks the next slot for the compressed output.
# At each run: remember the character, then move read until the character changes. The run's length is read - start.
# Write the character at write. If the run is longer than 1, write each digit of the count after it.
# Repeat until read reaches the end. write is then the new length.
# Tracing ["a","a","b","b","c","c","c"]: run a x2 -> a,2. run b x2 -> b,2. run c x3 -> c,3 -> ["a","2","b","2","c","3"], return 6.

#- Time: O(n)  read visits each element once.
#- Space: O(1)  two pointers, written in place.

# 1st Solution Follow ups:
# Q: Why can write never overtake read?
# A: A run of length L becomes at most 1 + len(str(L)) characters, which is never more than L, so we never overwrite characters we haven't read.

#2nd Solution- Build a List with groupby, Copy Back
from itertools import groupby
from typing import List
class Solution:
    def compress(self, chars: List[str]) -> int:
        # Time: O(n), Space: O(n)
        out = []
        for ch, group in groupby(chars):  #groupby yields each run of equal characters
            count = len(list(group))
            out.append(ch)
            if count > 1:
                out.extend(str(count))  #extend with a string adds each digit as its own character
        chars[:len(out)] = out  #overwrite the front of chars with the compressed result
        return len(out)

# 2nd Solution Logic:
# groupby splits the array into runs of equal characters.
# For each run, append the character, and if the run is longer than 1, append the digits of its length.
# Copy that result over the front of chars and return its length.

#- Time: O(n)  one pass.
#- Space: O(n)  the helper list.

# 2nd Solution Follow ups:
# Q: Why is this not the answer they want?
# A: The problem asks for O(1) extra space, this one builds a second list.


# ======================================================================================================
#18. Accounts Merge (LC 721) - DFS + Graph
# ======================================================================================================

#1. Restate the problem
#"So we're given a list of accounts, each one a name followed by emails, and two accounts belong to the same person if they share any email.
# We need to merge them, and return each merged account as the name followed by its emails in sorted order."

#2. Clarifying questions
#Could the input be large enough for recursive DFS to hit the recursion limit? (A long chain of linked accounts makes recursion deep, so I'd use an explicit stack or union find.)
#Will accounts keep arriving over time? (Union Find handles new accounts without rebuilding the graph.)
#Does the order of the merged accounts matter? (Any order is fine, only the emails inside each have to be sorted.)

#3. Strategy/method, trade offs
#Pattern: Graph connected components with DFS (emails are nodes, emails in the same account are connected), the "merge things that share an element" signal.
#- Alternatives I considered: Union Find over the emails. Repeatedly merging account sets that overlap, O(n^2).
#- I'm going with the email graph + DFS because linking every email of an account to its first email builds the graph in O(total emails), and each connected component is one person.
#- Trade off: O(E) space for the graph, and I use an explicit stack instead of recursion to avoid deep call stacks. Union Find has the same complexity and works better for streams.

#4. Edge cases
#Same name but no shared email -> stays as separate accounts, you can never merge by name alone.
#Accounts linked through a chain (A shares with B, B shares with C) -> all three merge into one.
#An account with a single email -> its own component.

#PSEUDOCODE
# FUNCTION accountsMerge(accounts):
#     graph = map of email -> set of connected emails, email_name = map of email -> owner's name
#     FOR each account:
#         first = account's first email
#         FOR each email in the account:
#             connect email and first in graph                      # emails in one account all connect through the first one
#             email_name[email] = account's name
#     seen = empty set, result = []
#     FOR each email in email_name:
#         IF email not in seen:                                     # a new component, start a DFS here
#             DFS from email, collecting every reachable email into comp, marking them seen
#             result.append([name of email] + sorted(comp))         # name first, then the emails sorted
#     RETURN result

#1st solution- Build an Email Graph, then DFS
from collections import defaultdict
from typing import List
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        # Time: O(E log E) for sorting, Space: O(E) where E = total emails
        graph = defaultdict(set)  #email -> the emails connected to it
        email_name = {}  #email -> its owner's name
        for acc in accounts:
            name, first = acc[0], acc[1]
            for email in acc[1:]:
                graph[first].add(email)  #connect every email of this account to the account's first email
                graph[email].add(first)
                email_name[email] = name
        seen = set()
        res = []
        for email in email_name:
            if email in seen:  #already part of a component we collected
                continue
            stack, comp = [email], []  #iterative DFS, collects every email connected to this one
            seen.add(email)
            while stack:
                node = stack.pop()
                comp.append(node)
                for nb in graph[node]:
                    if nb not in seen:
                        seen.add(nb)
                        stack.append(nb)
            res.append([email_name[email]] + sorted(comp))  #name first, then the sorted emails
        return res

# 1st Solution Logic:
# Treat every email as a node. For each account, connect all its emails to the account's first email, so emails in one account are in the same component.
# Remember which name goes with each email.
# Go through the emails. Whenever we reach one we haven't seen, start a DFS from it with a stack and collect every email we can reach. That's one person.
# Output the name followed by the sorted emails of that component.
# Tracing [["John","a","b"],["John","b","c"],["Mary","d"]]: a-b and b-c link a, b, c into one component, d is alone -> [["John","a","b","c"],["Mary","d"]].

#- Time: O(E log E)  building and walking the graph is linear, the sorting dominates.
#- Space: O(E)  the graph and the seen set.

# 1st Solution Follow ups:
# Q: Why can't I just merge accounts with the same name?
# A: Different people can share a name. Only a shared email proves two accounts are the same person.
#
# Potential interview follow up- What if new accounts keep arriving and I have to keep the merged result up to date?
# Yes. Use Union Find: each new email is unioned with the account's first email, so merging is nearly O(1) per email and I never rebuild the graph. That's the 2nd solution.

#2nd Solution- Union Find
from collections import defaultdict
from typing import List
class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        # Time: O(E log E), Space: O(E)
        parent = {}  #email -> its parent in the union find forest
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]  #path compression: skip a level so later finds are faster
                x = parent[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra  #attach one root under the other
        email_name = {}
        for acc in accounts:
            name = acc[0]
            for email in acc[1:]:
                if email not in parent:
                    parent[email] = email  #a new email starts as its own group
                email_name[email] = name
                union(acc[1], email)  #every email of the account joins the first email's group
        groups = defaultdict(list)
        for email in parent:
            groups[find(email)].append(email)  #group emails by their root
        return [[email_name[root]] + sorted(emails) for root, emails in groups.items()]

# 2nd Solution Logic:
# Give every email its own group, then for each account union every email with the account's first email.
# find(x) returns the root of x's group, and path compression keeps the trees flat.
# After processing all accounts, group the emails by their root. Each group is one person.
# Output the name of the group followed by its sorted emails.

#- Time: O(E log E)  unions and finds are almost constant, the sorting dominates.
#- Space: O(E)  the parent map and the groups.

# 2nd Solution Follow ups:
# Q: Why is Union Find better when accounts arrive over time?
# A: Adding an account is just a few unions. With the graph version I'd have to rebuild or extend the graph and re-run the DFS.


# ======================================================================================================
#19. Symmetric Tree (LC 101)
# ======================================================================================================

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

#1. Restate the problem
#"So we're given the root of a binary tree, and we need to return True if it's a mirror image of itself around its center."

#2. Clarifying questions
#Could the tree be very deep, like a long skewed chain? (Recursion depth equals the height, so an iterative version avoids stack overflow.)
#Do I compare only the values and the shape, or something else too? (Values and structure, which is what "mirror" means.)
#Will I also be asked to compare two different trees? (That's Same Tree, a close cousin, see the follow up.)

#3. Strategy/method, trade offs
#Pattern: Tree DFS comparing two subtrees as mirrors ("compare the left subtree with the mirror of the right subtree" signal).
#- Alternatives I considered: iterative BFS with a queue of node pairs. Serializing and comparing with the reverse, which breaks on duplicate values without null markers.
#- I'm going with the recursive mirror check because it states the definition directly: two nodes mirror each other if their values match and left mirrors right and right mirrors left.
#- Trade off: O(h) call stack, which is O(n) for a skewed tree. The BFS version avoids deep recursion but uses an O(width) queue.

#4. Edge cases
#Empty tree -> symmetric (True).
#Only a root -> True.
#One side has a child and the other doesn't -> False.
#Same values but a different shape (both children on the same side) -> False.

#PSEUDOCODE
# FUNCTION isSymmetric(root):
#     RETURN isMirror(root.left, root.right)                       # the tree is symmetric if its two halves mirror each other
# FUNCTION isMirror(a, b):
#     IF a is None AND b is None: RETURN True                      # both sides ended together, fine
#     IF a is None OR b is None: RETURN False                      # one side ended early, the shapes differ
#     RETURN a.val == b.val AND isMirror(a.left, b.right) AND isMirror(a.right, b.left)   # outer pair and inner pair must both mirror

#1st solution- Recursive Mirror Check
from typing import Optional
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        # Time: O(n), Space: O(h) call stack
        def is_mirror(a, b):
            if not a and not b:  #Base case: both sides are empty, which is fine
                return True
            if not a or not b:  #only one side is empty, so the shapes differ
                return False
            return a.val == b.val and is_mirror(a.left, b.right) and is_mirror(a.right, b.left)  #same value, and the outer pair and inner pair both mirror
        return is_mirror(root.left, root.right) if root else True

# 1st Solution Logic:
# A tree is symmetric if its left subtree is a mirror of its right subtree.
# is_mirror(a, b) compares two nodes: if both are empty it's fine, if only one is empty it fails.
# Otherwise their values must match, and a.left must mirror b.right (the outer pair), and a.right must mirror b.left (the inner pair).
# Start by comparing root.left and root.right.
# Tracing [1,2,2,3,4,4,3]: 2 vs 2 match, outer 3 vs 3 match, inner 4 vs 4 match -> True.

#- Time: O(n)  every node is visited at most once.
#- Space: O(h)  the recursion stack, h = tree height.

# 1st Solution Follow ups:
# Q: Why compare a.left with b.right, not b.left?
# A: A mirror flips left and right, so the left side of one half has to match the right side of the other.
#
# Potential interview follow up- Same Tree (LC 100): are two trees identical?
# Yes. Same recursion, but compare a.left with b.left and a.right with b.right instead of crossing them.
from typing import Optional
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # Time: O(n), Space: O(h)
        if not p and not q:
            return True
        if not p or not q or p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)  #same sides, not crossed

#2nd Solution- Iterative BFS with a Queue of Pairs
from collections import deque
from typing import Optional
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        # Time: O(n), Space: O(w) queue, w = max width
        if not root:
            return True
        queue = deque([(root.left, root.right)])  #pairs of nodes that must mirror each other
        while queue:
            a, b = queue.popleft()
            if not a and not b:  #both empty, nothing to check here
                continue
            if not a or not b or a.val != b.val:  #shape or value mismatch
                return False
            queue.append((a.left, b.right))  #outer pair
            queue.append((a.right, b.left))  #inner pair
        return True

# 2nd Solution Logic:
# Put the pair (root.left, root.right) into a queue.
# Take a pair out. If both are empty, skip it. If only one is empty or their values differ, return False.
# Otherwise queue the outer pair (a.left, b.right) and the inner pair (a.right, b.left).
# If the queue empties without a mismatch, every pair mirrored, so return True.

#- Time: O(n)  each node is handled once.
#- Space: O(w)  the queue holds at most one level of pairs.

# 2nd Solution Follow ups:
# Q: When would you choose this one?
# A: For very deep trees, since it doesn't use the call stack.
