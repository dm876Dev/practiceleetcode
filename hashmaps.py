#Sliding windows

#Fixed window syntax:
#a is the input array we were given, iterable
#k is the fixed window size/sum (k elements)
#cur is a counter, the current window's sum or avg  
#best = largest sum across al windows so far


#SLIDING WINDOW - Solutions
#Template: keep a window [l..r] over the array and slide it instead of recomputing it from scratch. Every element enters the
#window once and leaves once, so TIME COMPLEXITY IS O(n). Two flavors: FIXED size (always k elements) and DYNAMIC size (grow r, shrink l).

import bisect
from collections import defaultdict, Counter, deque
from typing import List, Optional


# ======================================================================================================
#TEMPLATES
# ======================================================================================================

#Syntax for Fixed sized window:
def sliding_window_fixed(a, k): #a = input array, k = window size, number of consecutive k elements
    cur = best = sum(a[:k]) #initialze the current sum and best answer with the calculated sum of the first k elements of array
    for r in range(k, len(a)): #iterate over a range starting from the k(end point of the window) to the end of the array, keep looping
        cur = cur + a[r] - a[r-k] #add to the current sum the new right element and substract the left old element of the current window
        best = max(best, cur) #min(), max() #update the best answer found so far with the largest between current window sum(counter) and best sum so far
    return best

#Syntax for Dynamic sized window:

#Longest subarray where sum of element is smaller than S(which is 15)-Dynamic
def sliding_window_dynamic_longest_sum(a, S):
    l, curr, best = -1, 0, 0
    for r in range(len(a)):
        curr += a[r]
        while curr >= S: ##You must shrink the window until it becomes valid (curr < S). Then you record its length.
            l += 1
            curr -= a[l]
        best = max(best, r - l) #do r-l because l starts before the start of array so like this gives accurate window length
    return best #so best gives maximum window length (longest subarray) found so far

#Flexible window, LONGEST valid (pseudocode):
# def sliding_window_flexible_longest(input): #Start with empty window and grow it one element at a time from the right
#   initialize window, ans
#   left = 0
#   for right in range(len(input)): #every time u add a new element check if window is still valid
#     append input[right] to window
#     while invalid(window): #if window is invalid, you start removing elements from the left until becomes valid again
#       remove input[left] from window
#       left += 1
#     ans = max(ans, window size) #once window is valid update your answer (this line sits INSIDE the for loop, after the while)
#   return ans

#Flexible window, SHORTEST valid (pseudocode), the mirror image of longest:
#   for right in range(len(input)):
#     append input[right] to window
#     while valid(window): #record while it's VALID, then shrink to look for something even shorter
#       ans = min(ans, window size)
#       remove input[left] from window
#       left += 1
#Longest: shrink while INVALID, record after the while. Shortest: record while VALID, shrink inside the while.


# ======================================================================================================
#1. Maximum Sum of Distinct Subarrays With Length K (LC 2461) - Fixed
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a number k, and we need to return the maximum sum among all subarrays of length exactly k
# whose elements are ALL distinct, or 0 if there isn't one."

#2. Clarifying questions
#Are the values small and bounded (like 1..10^5)? (If so, a plain count array replaces the hash map.)
#Is the array fully in memory, or could it stream in? (The window only keeps k elements, so it still works.)
#Do you want just the best sum, or also where that window starts? (Then I save the start index whenever best improves.)

#3. Strategy/method, trade offs
#Pattern: This is a fixed-size window problem with a distinctness condition: keep the sum and the number of unique values in each window of k elements.
#- Alternatives I considered: Rebuild a set and sum for every window, which takes O(n * k) time. A dynamic window with a set also works in O(n) time and O(k) space.
#- I'm going with: Use a count map and a fixed window. Add the new right value, remove the value that leaves, and update the best sum whenever the window has k distinct values.
#- Why it fits: A window of exactly k elements is valid when its count map has k keys, and updating the sum and counts takes O(1) average time per step.
#- Trade off: O(n) time and O(k) space; the count map uses extra memory, but avoids rebuilding the set for every window.

#4. Edge cases
#No valid window (e.g. all values equal) -> return 0.
#k = 1 -> every window is distinct, answer is the max element.
#Count hits 0 after removing the old element -> delete the key, otherwise len(count) lies about distinct values.

#PSEUDOCODE
# FUNCTION maximumSubarraySum(nums, k):
#     count = map of num -> how many times it's in the window        # tells us what's inside, and how many DIFFERENT values
#     cur = 0, best = 0                                              # cur = window sum, best stays 0 if no window is valid
#     FOR r from 0 to len(nums) - 1:
#         cur += nums[r], count[nums[r]] += 1                        # the new right element enters the sum and the map
#         IF r >= k:                                                 # window now has k + 1 elements, one too many
#             cur -= nums[r - k], count[nums[r - k]] -= 1            # the old left element leaves the sum and the map
#             IF count[nums[r - k]] == 0: delete that key            # so size of count is exactly the number of distinct values
#         IF r >= k - 1 AND size of count == k:                      # window is full, and k keys means all k values differ
#             best = max(best, cur)                                  # valid window, does its sum beat the best?
#     RETURN best

#1st solution- Fixed Window + Count Map
class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # Time: O(n), Space: O(k)
        count = {}  #value -> how many times it appears in the current window
        cur = best = 0  #cur = sum of the window, best = best valid sum so far (0 matches "no valid window")
        for r in range(len(nums)):
            cur += nums[r]  #pull the new right element into the sum...
            count[nums[r]] = count.get(nums[r], 0) + 1  #...and into the count map
            if r >= k:  #window now holds k + 1 elements, so drop the old left one
                old = nums[r - k]  #the element that just fell out of the window
                cur -= old
                count[old] -= 1
                if count[old] == 0:
                    del count[old]  #delete at zero so len(count) really means "distinct values in the window"
            if r >= k - 1 and len(count) == k:  #window is full AND has k different values, so all of them are distinct
                best = max(best, cur)
        return best

# 1st Solution Logic:
# Fixed window: each step adds nums[r] and removes nums[r-k], so cur is always the window sum in O(1).
# The count map says what's inside. If it has k keys the k elements are all different, so the window is valid and competes for best.
# Tracing [1,5,4,2,9,9,9], k=3: window sums 10, 11, 15 are all distinct, then [2,9,9] and [9,9,9] have repeats and are skipped -> 15.

#- Time: O(n)  each element enters and leaves the window once.
#- Space: O(k)  the map never holds more than k values.

# 1st Solution Follow ups:
# Q: Why delete the key when its count hits zero?
# A: So the size of the map is the number of distinct values, that's what the validity check relies on.
# Q: Why does best start at zero?
# A: The problem wants zero when no window qualifies.
#
# Potential interview follow up- What if I need the NUMBER of valid windows instead of the best sum?
# Yes. Same loop, but instead of the max, add one to a counter whenever r >= k - 1 and len(count) == k.

#PSEUDOCODE
# FUNCTION maximumSubarraySum(nums, k):
#     window = empty set, l = 0, cur = 0, best = 0                   # the set only ever holds distinct values, at most k of them
#     FOR r from 0 to len(nums) - 1:
#         WHILE nums[r] in window OR size of window == k:           # can't add it: it's a repeat, or the window is already full
#             remove nums[l] from window, cur -= nums[l], l += 1     # push out the leftmost value until there's room
#         add nums[r] to window, cur += nums[r]                      # now it's safe to take the new right element
#         IF size of window == k: best = max(best, cur)              # k distinct values in the window, so it's a valid candidate
#     RETURN best

#2nd Solution- Dynamic Window with a Set (window is always distinct)
class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        # Time: O(n), Space: O(k)
        window = set()  #values currently in the window, always all distinct
        l = cur = best = 0  #l = left edge, cur = window sum
        for r in range(len(nums)):
            while nums[r] in window or len(window) == k:  #invalid to add: nums[r] is a repeat, or the window is already full
                window.remove(nums[l])  #drop the leftmost value
                cur -= nums[l]
                l += 1
            window.add(nums[r])  #now it's safe to add the new right element
            cur += nums[r]
            if len(window) == k:  #full and distinct
                best = max(best, cur)
        return best

#2nd Solution Logic: the window is always distinct and never longer than k. Before adding nums[r], shrink from the left while nums[r] is already inside or the window is full. Then add it, and if we hold k values, record the sum.
#- Time: O(n)  each element is added and removed at most once.
#- Space: O(k)  the set.

# 2nd Solution Follow ups:
# Q: Which one would you write first?
# A: The count map, since it's the fixed window template straight up. The set version is nice when I think of it as a flexible window.


# ======================================================================================================
#2. Maximum Average Subarray I (LC 643) - Fixed
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a number k, and we need to return the maximum AVERAGE of any contiguous subarray of length k."

#2. Clarifying questions
#Will I be asked for many different k on the same array? (Then I build prefix sums once and reuse them.)
#Is the array fully in memory, or could it stream in? (The window only needs the last k elements.)
#Do you want just the average, or also where that window starts?

#3. Strategy/method, trade offs
#Pattern: This is a fixed-size sliding window problem: because every window has k elements, the window with the largest sum also has the largest average.
#- Alternatives I considered: Recalculate every window sum in O(n * k) time, or build prefix sums for O(n) time and O(n) space.
#- I'm going with: Keep a running sum for the current k-element window, update it by adding the new value and subtracting the value that leaves, then divide the best sum by k.
#- Why it fits: The window size never changes, so comparing sums is equivalent to comparing averages and each slide only needs two updates.
#- Trade off: O(n) time and O(1) space; prefix sums are more reusable if I need to answer many range-sum queries on the same array.

#4. Edge cases
#k = n -> only one window, the loop doesn't run and best is the first window.
#All negatives -> why best starts as the first window's sum, starting at 0 would give a wrong answer.
#k = 1 -> max element.

#1st solution- Fixed Window (SAME AS TEMPLATE ABOVE)
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        # Time: O(n), Space: O(1)
        cur = best = sum(nums[:k])  #sum of the first window, also the best so far
        for r in range(k, len(nums)):  #r is the new right edge, the window is nums[r-k+1 .. r]
            cur += nums[r] - nums[r-k]  #slide: add the new right element, drop the old left one
            best = max(cur, best)  #keep the largest window sum
        return (best / k)  #divide once at the end since every window has exactly k elements

# 1st Solution Logic:
# Every window has k elements, so the biggest average is just the biggest sum divided by k.
# Slide the window one step at a time: add the new element on the right, subtract the one that left on the left.
# Tracing [1,12,-5,-6,50,3], k=4: window sums are 2, 51, 42 -> best 51 -> 51 / 4 = 12.75.

#- Time: O(n)  one pass.
#- Space: O(1)  just cur and best.

# 1st Solution Follow ups:
# Q: Why start best at the first window and not zero?
# A: With all negatives zero would beat every real window and give the wrong answer.
# Q: Why divide only once at the end?
# A: Every window has the same size k, so comparing sums gives the same winner and avoids float drift.
#
# Potential interview follow up- What if the window length can be ANY length at least k (LC 644)?
# Yes. Then sliding doesn't work directly, I'd binary search the answer: for a guess m, subtract m from every element and check with prefix sums
# whether some subarray of length at least k has a non negative sum. That's O(n log(range)).

#2nd Solution- Prefix Sums
class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        # Time: O(n), Space: O(n)
        pre = [0]  #pre[i] = sum of the first i elements
        for x in nums:
            pre.append(pre[-1] + x)
        best = max(pre[i + k] - pre[i] for i in range(len(nums) - k + 1))  #pre[i+k] - pre[i] = sum of nums[i .. i+k-1], the window starting at i
        return best / k

#2nd Solution Logic: a window's sum is the difference of two prefix sums, so every window costs O(1) without sliding. Same answer, but it spends O(n) space on the prefix array.
#- Time: O(n)  one pass to build, one pass to compare.
#- Space: O(n)  the prefix array.

# 2nd Solution Follow ups:
# Q: Why prefer the slide over prefix sums here?
# A: Same time, but the slide needs constant space.


# ======================================================================================================
#3. Minimum Size Subarray Sum (LC 209) - Dynamic
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of positive integers and a target, and we need to return the length of the SHORTEST contiguous subarray whose sum is
# at least the target, or 0 if none exists."

#2. Clarifying questions
#Do you want just the length, or also the subarray itself? (Then I save l and r whenever best improves.)
#Will I get many different targets on the same array? (Then I build prefix sums once and binary search each target.)
#Is memory tight? (The window uses O(1) extra space, the prefix sum + binary search version uses O(n).)

#3. Strategy/method, trade offs
#Pattern: This is a shortest-valid-subarray problem: expand the window until its sum reaches the target, then shrink it while it remains valid to find the shortest length.
#- Alternatives I considered: Check every subarray in O(n^2) time. Prefix sums with binary search take O(n log n) time and O(n) space when all numbers are positive.
#- I'm going with: Use a dynamic window with a running sum. Move r forward, and while the sum is at least target, record the length and remove the leftmost value.
#- Why it fits: All values are positive, so removing values from the left can only decrease the sum, letting the window safely search for shorter valid subarrays.
#- Trade off: O(n) time and O(1) space; this approach relies on positive numbers and does not work in general when negatives are allowed.

#4. Edge cases
#No window reaches target -> best never changes, return 0.
#Single element already >= target -> answer 1.
#Whole array needed -> answer n.

#PSEUDOCODE
# FUNCTION minSubArrayLen(target, nums):
#     l = 0, curr = 0                                                # curr = sum of the window nums[l..r]
#     best = len(nums) + 1                                           # longer than any real window, so the first valid one replaces it
#     FOR r from 0 to len(nums) - 1:
#         curr += nums[r]                                            # grow the window by one on the right
#         WHILE curr >= target:                                      # the window is valid, so it's worth recording
#             best = min(best, r - l + 1)                            # +1 because l and r are both inside the window
#             curr -= nums[l], l += 1                                # shrink, a SHORTER window might still be valid
#     RETURN best, or 0 if best never changed                      # best never changed means no window reached the target

#1st solution- Dynamic Window (shortest)
class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        # Time: O(n), Space: O(1)
        l, curr, best = 0, 0, len(nums) + 1 #large window length(more than possible) so first actual smallest window can replace it, not hard to find
        for r in range (len(nums)):
            curr += nums[r]
            while curr >= target: #the window is already valid (curr >= target), you record its length, then shrink it to see if you can find an even shorter valid window.
                best = min(best, r - l + 1) #start with to find valid window length #add 1 bc l is the first index
                curr -= nums[l] #move left pointer inward
                l += 1
        return best if best != len(nums) + 1 else 0 #in problem!

# 1st Solution Logic:
# Grow the window by one element each step. The moment its sum reaches the target it's valid, so record the length, then keep shrinking from the left while it stays valid.
# Everything is positive, so shrinking only lowers the sum, which means we never skip a better window.
# Tracing [2,3,1,2,4,3], target 7: [2,3,1,2]=8 -> record 4, shrink... [4,3]=7 -> record 2 -> answer 2.

#- Time: O(n)  l and r only move forward, each element enters and leaves once.
#- Space: O(1)  a few variables.

# 1st Solution Follow ups:
# Q: Why a while loop and not an if for the shrink?
# A: One new element can make several left elements removable, so I keep shrinking until the window is no longer valid.
# Q: Why does it need positive numbers?
# A: With negatives, removing an element can raise the sum, so the window isn't monotonic and shrinking can skip answers.
#
# Potential interview follow up- What if the array can contain negatives?
# Yes. The sliding window breaks, so I'd use prefix sums with a monotonic deque of candidate start indices. O(n) time, and it handles negatives.
# For positives only, the O(n log n) prefix sum + binary search version is the 2nd solution below.

#PSEUDOCODE
# FUNCTION minSubArrayLen(target, nums):
#     pre = prefix sums, pre[0] = 0, pre[i] = sum of the first i elements   # sum of nums[i..j-1] is pre[j] - pre[i]
#                                                                           # all positive, so pre is strictly increasing (sorted)
#     FOR each start index i:
#         j = first index where pre[j] >= pre[i] + target            # binary search: the earliest end that reaches the target
#         IF j exists: best = min(best, j - i)                       # nums[i..j-1] has length j - i
#     RETURN best, or 0 if no start ever found a long enough subarray

#2nd Solution- Prefix Sums + Binary Search
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # Time: O(n log n), Space: O(n)
        pre = [0]  #pre[i] = sum of the first i elements, strictly increasing because everything is positive
        for x in nums:
            pre.append(pre[-1] + x)
        best = len(nums) + 1
        for i in range(len(nums)):  #i = start of the subarray
            j = bisect.bisect_left(pre, pre[i] + target)  #first index j where pre[j] >= pre[i] + target, so nums[i .. j-1] sums to at least target
            if j <= len(nums):  #j past the end means no subarray starting at i is big enough
                best = min(best, j - i)  #length of nums[i .. j-1]
        return best if best != len(nums) + 1 else 0

#2nd Solution Logic: prefix sums turn "sum of nums[i..j-1]" into pre[j] - pre[i]. For each start i we binary search the first end that reaches the target, which works because the prefix array is sorted.
#- Time: O(n log n)  a binary search for each start.
#- Space: O(n)  the prefix array.

# 2nd Solution Follow ups:
# Q: Why is the binary search allowed?
# A: All numbers are positive, so the prefix sums are strictly increasing and therefore sorted.


# ======================================================================================================
#4. Minimum Operations to Reduce X to Zero (LC 1658) - Dynamic
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of positive integers and a number x, and each operation removes the leftmost or rightmost element and subtracts it from x.
# We need the MINIMUM number of operations to bring x to exactly 0, or -1 if it's impossible."

#2. Clarifying questions
#Do you want just the number of operations, or also which ends were removed? (Then I save the best window's l and r, everything outside it was removed.)
#How large can the sum get, could it overflow a 32 bit int? (Python doesn't care, Java would need a long.)
#Is memory tight? (The window uses O(1) extra space, the prefix map uses O(n).)

#3. Strategy/method, trade offs
#Pattern: This is a longest-subarray transformation problem: instead of choosing what to remove from the ends, find the longest contiguous middle section that can stay.
#- Alternatives I considered: Try every prefix and suffix combination in O(n^2) time. A prefix-sum hash map takes O(n) time and O(n) space and also works when values can be negative.
#- I'm going with: Set target = total - x, then use a dynamic window to find the longest subarray with that sum. The minimum number of removals is n minus that window length.
#- Why it fits: Removing from the two ends leaves one contiguous middle section, and keeping the longest valid middle means removing the fewest elements.
#- Trade off: O(n) time and O(1) space, but the sliding-window version depends on all numbers being positive.

#4. Edge cases
#x bigger than the total -> target is negative, return -1.
#x equals the total -> target is 0, the middle is empty, answer is n.
#No middle subarray with that sum -> best stays -1, return -1.

#PSEUDOCODE
# FUNCTION minOperations(nums, x):
#     target = sum(nums) - x                                         # removed ends add to x, so the KEPT middle adds to total - x
#     IF target < 0: RETURN -1                                       # we'd need to remove more than the whole array
#     l = 0, curr = 0, best = -1                                     # best = longest valid middle, -1 means none found yet
#     FOR r from 0 to len(nums) - 1:
#         curr += nums[r]                                            # grow the middle on the right
#         WHILE curr > target: curr -= nums[l], l += 1               # too big, positives mean only removing from the left can fix it
#         IF curr == target: best = max(best, r - l + 1)             # exact sum, and the LONGEST middle means the FEWEST removals
#     RETURN len(nums) - best, or -1 if best == -1                   # whatever is outside the window is what we removed

#1st solution- Dynamic Window on the Middle (longest)
class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        # Time: O(n), Space: O(1)
        target = sum(nums) - x  #the sum the kept middle part must have
        if target < 0:  #we'd have to remove more than the whole array
            return -1
        l, curr, best = 0, 0, -1  #best = longest valid middle length, -1 means none found yet
        for r in range(len(nums)):
            curr += nums[r]  #grow the window to the right
            while curr > target:  #window sum too big, so it's invalid: shrink from the left
                curr -= nums[l]
                l += 1
            if curr == target:  #valid window with exactly the sum we need
                best = max(best, r - l + 1)  #we want the LONGEST one
        return len(nums) - best if best != -1 else -1  #elements outside the window are the ones we removed

# 1st Solution Logic:
# Removing from both ends means what's left in the middle has sum total - x, so we want the longest subarray with that exact sum.
# Grow r, and while the sum goes over the target shrink from the left. Positives mean a smaller sum can only come from removing elements, so shrinking is safe.
# Whenever the sum equals the target we record the length. Operations = n minus the longest kept window.
# Tracing [1,1,4,2,3], x=5: total 11, target 6. Longest subarray summing to 6 is [1,1,4] with length 3 -> 5 - 3 = 2.

#- Time: O(n)  each element enters and leaves the window once.
#- Space: O(1)  a few variables.

# 1st Solution Follow ups:
# Q: Why look for the longest middle and not the shortest ends?
# A: Fewer removals means a longer kept middle, and the middle is one contiguous piece so a window can find it.
# Q: Why is target equal to zero handled correctly?
# A: Every element is positive, so the window shrinks to empty with sum zero, its length is zero, and the answer becomes n.
#
# Potential interview follow up- What if the numbers can be zero or negative?
# Yes. The shrinking logic breaks, so I'd use the prefix sum hash map from the hash map file: store the FIRST index of each prefix sum and look up running - target. That's the 2nd solution.

#PSEUDOCODE
# FUNCTION minOperations(nums, x):
#     target = sum(nums) - x, IF target < 0: RETURN -1               # same reframe: find the longest middle that sums to target
#     first = {0: -1}                                                # prefix sum -> FIRST index it appeared at, -1 = empty prefix
#     running = 0, best = 0 if target == 0 else -1                   # target 0 means keep nothing, which is a valid middle of length 0
#     FOR each (i, num) in nums:
#         running += num                                             # prefix sum up to index i
#         IF (running - target) in first:                            # an earlier prefix exactly target behind us
#             best = max(best, i - first[running - target])          # the stretch between them sums to target
#         IF running not in first: first[running] = i                # only store the FIRST time, earlier start = longer span
#     RETURN len(nums) - best, or -1 if best == -1

#2nd Solution- Prefix Sum Hash Map (longest subarray with sum = target)
class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        # Time: O(n), Space: O(n)
        target = sum(nums) - x
        if target < 0:
            return -1
        first = {0: -1}  #prefix sum -> the FIRST index it appeared at (-1 for the empty prefix), keeping the first gives the longest span
        running = 0
        best = 0 if target == 0 else -1  #target 0 means we keep nothing (remove everything), an empty middle of length 0 is valid
        for i, num in enumerate(nums):
            running += num
            if running - target in first:  #an earlier prefix exactly target behind us, so the stretch between sums to target
                best = max(best, i - first[running - target])
            if running not in first:  #only store the first time, never overwrite
                first[running] = i
        return len(nums) - best if best != -1 else -1

#2nd Solution Logic: sum(i..j) = prefix[j] - prefix[i-1]. For each right end we look for an earlier prefix equal to running - target, and the earliest one gives the longest subarray.
#- Time: O(n)  one pass.
#- Space: O(n)  the prefix map.

# 2nd Solution Follow ups:
# Q: Why store the first index and never overwrite?
# A: The earliest matching prefix gives the longest subarray, and we want the longest middle.


# ======================================================================================================
#5. Longest Substring Without Repeating Characters (LC 3) - Dynamic
# ======================================================================================================

#1. Restate the problem
#"So we're given a string, and we need to return the length of the longest substring that has no repeated characters."

#2. Clarifying questions
#Is the comparison case sensitive, is 'a' the same as 'A'? (Decides whether I lowercase first.)
#If you want the substring itself, which one do I return on a tie, the first? (I'd save the start index whenever best improves.)
#Could the string stream in? (The window only needs the current characters, so it still works.)

#3. Strategy/method, trade offs
#Pattern: This is a longest-substring window problem: keep a window with no repeated characters and track the longest valid length.
#- Alternatives I considered: Check every substring, which takes O(n^2) or more. A last-seen index map can jump the left pointer directly past a repeated character.
#- I'm going with: Use a set of characters in the current window. When the next character is already present, move l forward and remove characters until the old copy is gone; then add the new character.
#- Why it fits: The set tells us in O(1) average time whether adding a character would create a repeat, so the window stays valid as it grows.
#- Trade off: O(n) time and O(k) space for k distinct characters; the last-seen map is also O(n) time but can move l in one step instead of shrinking one character at a time.

#4. Edge cases
#Empty string -> 0.
#All same characters -> 1.
#All distinct -> the whole string.

#PSEUDOCODE
# FUNCTION lengthOfLongestSubstring(s):
#     window = empty set, l = 0, best = 0                            # the set holds the characters currently in the window
#     FOR r from 0 to len(s) - 1:
#         WHILE s[r] in window:                                      # adding s[r] would make a repeat, so the window is invalid
#             remove s[l] from window, l += 1                        # drop from the left until the old copy of s[r] is gone
#         add s[r] to window                                         # window is valid again, take the new character
#         best = max(best, r - l + 1)                                # a valid window, does its length beat the best?
#     RETURN best

#1st solution- Dynamic Window with a Set
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Time: O(n), Space: O(k) distinct characters
        window = set()  #characters currently in the window, always all distinct
        l = best = 0  #l = left edge, best = longest valid window so far
        for r in range(len(s)):
            while s[r] in window:  #adding s[r] would create a repeat, so the window is invalid until the old copy leaves
                window.remove(s[l])  #drop the leftmost character
                l += 1
            window.add(s[r])  #window is valid again, add the new right character
            best = max(best, r - l + 1)  #record the length (r - l + 1 because l is the first index inside the window)
        return best

# 1st Solution Logic:
# Grow the window one character at a time. If the new character is already inside, shrink from the left until that old copy is gone, so the window always has no repeats.
# After it's valid again, its length competes for best.
# Tracing "abcabcbb": a,b,c -> 3. Next a repeats, drop a -> "bca" 3. Next b repeats, drop b -> "cab" 3 ... best stays 3.

#- Time: O(n)  every character is added and removed at most once.
#- Space: O(k)  the set holds at most k distinct characters.

# 1st Solution Follow ups:
# Q: Why a while loop to shrink?
# A: The old copy of the character can be anywhere in the window, so I may need to drop several characters.
# Q: Why r - l + 1 for the length?
# A: Both ends are inclusive, so I add one.
#
# Potential interview follow up- What if the rule is "at most k DISTINCT characters" (LC 340)?
# Yes. Use a count map instead of a set, and shrink while the number of keys is greater than k.
class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        # Time: O(n), Space: O(k)
        count = {}  #char -> how many times it's in the window
        l = best = 0
        for r in range(len(s)):
            count[s[r]] = count.get(s[r], 0) + 1  #add the new right character
            while len(count) > k:  #too many distinct characters, the window is invalid
                count[s[l]] -= 1
                if count[s[l]] == 0:
                    del count[s[l]]  #delete at zero so len(count) is the distinct count
                l += 1
            best = max(best, r - l + 1)
        return best

#PSEUDOCODE
# FUNCTION lengthOfLongestSubstring(s):
#     last = map of char -> the latest index it appeared at          # lets us jump l instead of removing one by one
#     l = 0, best = 0
#     FOR each (r, c) in s:
#         IF c in last AND last[c] >= l:                             # the old copy is INSIDE the window, a real repeat
#             l = last[c] + 1                                        # jump l to just past it, the window is valid again
#         last[c] = r                                                # always remember the newest index of c
#         best = max(best, r - l + 1)
#     RETURN best

#2nd Solution- Last Seen Index (l jumps instead of shrinking)
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Time: O(n), Space: O(k)
        last = {}  #char -> the most recent index it appeared at
        l = best = 0
        for r, c in enumerate(s):
            if c in last and last[c] >= l:  #the previous copy is INSIDE the current window, so it's a real repeat
                l = last[c] + 1  #jump the left edge just past that old copy
            last[c] = r  #always remember the newest index
            best = max(best, r - l + 1)
        return best

#2nd Solution Logic: instead of removing characters one by one, remember where each character last appeared, and when it repeats inside the window, jump l straight past that old copy.
#- Time: O(n)  l only moves forward and each character is visited once.
#- Space: O(k)  the map.

# 2nd Solution Follow ups:
# Q: Why check last[c] >= l?
# A: The old copy may be to the left of the window already, which is not a repeat inside the window, and moving l backwards would be wrong.


# ======================================================================================================
#6. Max Consecutive Ones (LC 485) - Dynamic
# ======================================================================================================

#1. Restate the problem
#"So we're given a binary array, and we need to return the length of the longest run of consecutive 1s."

#2. Clarifying questions
#Do you want just the length of the longest run, or also where it starts?
#Could the data stream in? (A running counter works online with O(1) memory.)
#Might a follow up let me flip up to k zeros? (Then I use the window with a zero count, same code with a bigger limit.)

#3. Strategy/method, trade offs
#Pattern: This is a longest-valid-window problem where valid means the window contains no zeros; count zeros so the window can be kept valid as it grows.
#- Alternatives I considered: Use a simple running streak counter for O(n) time and O(1) space. That is shorter for this exact problem but does not extend as directly to allowing k zero flips.
#- I'm going with: Use a dynamic window and track the number of zeros. When that count exceeds zero, move l forward until the window contains no zeros, then update the longest length.
#- Why it fits: The number of zeros tells us exactly when the window stops being a run of ones, and shrinking restores the condition before we record its length.
#- Trade off: O(n) time and O(1) space; the running counter is simpler here, while the window approach adapts to the version that allows up to k zeros.

#4. Edge cases
#All ones -> the whole array.
#All zeros -> 0.
#Empty array -> 0.

#PSEUDOCODE
# FUNCTION findMaxConsecutiveOnes(nums):
#     l = 0, zeros = 0, best = 0                                     # zeros = how many zeros are currently inside the window
#     FOR r from 0 to len(nums) - 1:
#         IF nums[r] == 0: zeros += 1                                # a zero entered, the window is now invalid
#         WHILE zeros > 0:                                           # our limit is 0 zeros, so shrink until none are left
#             IF nums[l] == 0: zeros -= 1                            # the element leaving was a zero, so the count drops
#             l += 1
#         best = max(best, r - l + 1)                                # window is all ones now, record its length
#     RETURN best                                                    # (for LC 1004 change the WHILE to: zeros > k)

#1st solution- Dynamic Window (count zeros inside)
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        l = zeros = best = 0  #l = left edge, zeros = how many zeros are inside the window
        for r in range(len(nums)):
            if nums[r] == 0:
                zeros += 1  #a zero entered the window
            while zeros > 0:  #limit is 0 zeros, so any zero makes the window invalid
                if nums[l] == 0:
                    zeros -= 1  #the zero is leaving, window becomes valid again
                l += 1
            best = max(best, r - l + 1)  #window is all ones, record its length
        return best

# 1st Solution Logic:
# Grow r every step. A zero entering makes the window invalid, so shrink from the left until that zero has left, which leaves the window empty or all ones.
# After that the window is all ones and its length competes for best.
# Tracing [1,1,0,1,1,1]: window grows to 2, the zero empties it, then it grows to 3 -> best 3.

#- Time: O(n)  l and r only move forward.
#- Space: O(1)  a few variables.

# 1st Solution Follow ups:
# Q: Why track the number of zeros and not just the length?
# A: Validity depends on how many zeros are inside, so the count is the window's state.
#
# Potential interview follow up- Max Consecutive Ones III (LC 1004): you can flip at most k zeros?
# Yes. Exact same code, just change the limit: shrink while zeros > k instead of zeros > 0.
class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        # Time: O(n), Space: O(1)
        l = zeros = best = 0
        for r in range(len(nums)):
            if nums[r] == 0:
                zeros += 1
            while zeros > k:  #more than k zeros, so too many flips needed, shrink until it's at most k
                if nums[l] == 0:
                    zeros -= 1
                l += 1
            best = max(best, r - l + 1)
        return best

#2nd Solution- Running Streak Counter
class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        cur = best = 0  #cur = length of the current run of ones
        for num in nums:
            cur = cur + 1 if num == 1 else 0  #a one extends the run, a zero resets it to 0
            best = max(best, cur)
        return best

#2nd Solution Logic: the window only ever holds ones, so instead of moving l we just count how long the current run is and reset it at every zero.
#- Time: O(n)  one pass.
#- Space: O(1)  two counters.

# 2nd Solution Follow ups:
# Q: When would you pick this over the window?
# A: For this exact problem, it's simpler. The window is the one to use if they ask about flipping k zeros.


# ======================================================================================================
#7. Best Time to Buy and Sell Stock (LC 121)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of prices by day, and we need to return the maximum profit from buying on one day and selling on a LATER day, or 0 if no profit is possible."

#2. Clarifying questions
#Do you want just the max profit, or also the buy and sell days? (Then I track the buy day and the best sell day.)
#Is there any transaction fee or cooldown? (That would turn it into a DP problem.)
#Could prices stream in? (The buy pointer and best profit work online.)

#3. Strategy/method, trade offs
#Pattern: This is a one-pass minimum-so-far problem: keep the cheapest price seen before the current day and use it to calculate the best possible sale profit.
#- Alternatives I considered: Try every buy and sell pair in O(n^2) time and O(1) space. A suffix minimum approach also takes O(n) time but uses O(n) extra space.
#- I'm going with: Scan prices from left to right. If today's price is lower, update the best buy price; otherwise, calculate today's profit and update the maximum.
#- Why it fits: The buy day must come before the sell day, so the cheapest price seen so far is the only earlier price needed to evaluate each sale day.
#- Trade off: O(n) time and O(1) space; the scan is efficient because it keeps only the minimum price and best profit rather than storing every possible pair.

#4. Edge cases
#Prices only go down -> best stays 0.
#Single price -> 0.
#Lowest price is the last day -> no sell day after it, profit from earlier pairs still counts.

#PSEUDOCODE
# FUNCTION maxProfit(prices):
#     l = 0, best = 0                                                # l = cheapest buy day seen so far, best stays 0 if prices only fall
#     FOR r from 1 to len(prices) - 1:                               # r = the day we try to sell, always after l
#         IF prices[r] < prices[l]: l = r                            # cheaper day found, buying here beats every earlier buy day
#         ELSE: best = max(best, prices[r] - prices[l])              # otherwise it's a sell day, profit = sell price - buy price
#     RETURN best

#1st solution- Two Pointer Window (l = buy, r = sell)
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        l, best = 0, 0  #l = index of the best buy day so far, best = best profit so far
        for r in range(1, len(prices)):  #r = the sell day, always after l
            if prices[r] < prices[l]:  #found a cheaper day, a better place to buy
                l = r  #move the buy day forward, the window restarts from here
            else:
                best = max(best, prices[r] - prices[l])  #profit if we bought at l and sell at r
        return best

# 1st Solution Logic:
# l is the cheapest day seen so far and r is the day we try to sell on. A cheaper price at r means every future sale is better if we buy at r instead, so l jumps to r.
# Otherwise r is a possible sell day, so we compare its profit against the best.
# Tracing [7,1,5,3,6,4]: l=0, r=1 price 1 is cheaper -> l=1. r=2 profit 4, r=3 profit 2, r=4 profit 5, r=5 profit 3 -> best 5.

#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 1st Solution Follow ups:
# Q: Why can l jump straight to r instead of shrinking one step at a time?
# A: A cheaper price at r beats every earlier buy day for every future sale, so there's nothing in between worth keeping.
#
# Potential interview follow up- What if I can make as many transactions as I want (LC 122)?
# Yes. Add every upward step: whenever tomorrow's price is higher than today's, take that difference. O(n) time, O(1) space.
class Solution:
    def maxProfitUnlimited(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        return sum(max(0, b - a) for a, b in zip(prices, prices[1:]))  #zip pairs each price with the next one, and we keep only the gains

#2nd Solution- Brute Force
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time: O(n^2), Space: O(1)
        best = 0
        for i in range(len(prices)):  #buy day
            for j in range(i + 1, len(prices)):  #sell day, always after the buy day
                best = max(best, prices[j] - prices[i])
        return best

#2nd Solution Logic: try every buy and sell pair with the sell day after the buy day, keep the largest difference.
#- Time: O(n^2)  every pair.
#- Space: O(1)  one variable.

# 2nd Solution Follow ups:
# Q: How does the window fix this?
# A: It never re-checks old buy days, since the cheapest one so far is the only buy day that can matter for any later sale.


# ======================================================================================================
#8. Contains Duplicate (LC 217)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array, and we need to return True if any value appears at least twice, and False if all are distinct."

#2. Clarifying questions
#Am I allowed to sort the input? (That opens up the O(1) extra space approach.)
#Is memory tight? (Decides set vs sorting.)
#Could this be a stream? (Then the set is the online answer.)

#3. Strategy/method, trade offs
#Pattern: This is a duplicate-detection problem: keep the values already seen and return as soon as the current value appears again.
#- Alternatives I considered: Sort and compare neighboring values in O(n log n) time and O(1) extra space if sorting in place is allowed. Brute force compares every pair in O(n^2) time.
#- I'm going with: Use a set and scan once. If a value is already in the set, return True; otherwise add it and continue.
#- Why it fits: A set provides average O(1) membership checks, so the first repeated value is found without comparing it against every earlier value.
#- Trade off: O(n) time and O(n) space; sorting saves auxiliary space but takes longer and changes the input order.

#4. Edge cases
#Empty or single element -> False.
#Duplicate at the very end -> still caught.
#All identical -> True at the second element.

#1st solution- Growing Window (set)
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Time: O(n), Space: O(n)
        seen = set()  #every value so far, the window that never shrinks
        for num in nums:
            if num in seen:  #already in the window, a duplicate
                return True
            seen.add(num)  #first time we see it, add it to the window
        return False

# 1st Solution Logic:
# A set stores unique values and checks membership in O(1), so the first value we've seen before gets caught immediately.
# Tracing [1,2,3,1]: add 1, 2, 3, then 1 is already in seen -> True.

#- Time: O(n)  one pass.
#- Space: O(n)  worst case all distinct.

# 1st Solution Follow ups:
# Q: How does this connect to LC 219?
# A: 219 is the same loop but the window is capped at k elements, so old values are removed.
#
# Potential interview follow up- Can you do it with O(1) extra space?
# Yes. Sort in place and compare neighbors (2nd solution), O(n log n) time. The trade off is I mutate the input and lose linear time.

#2nd Solution- Sorting
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Time: O(n log n), Space: O(1) extra (sorts the caller's array in place)
        nums.sort()  #equal values end up right next to each other
        for i in range(1, len(nums)):  #start at 1 so nums[i - 1] always exists
            if nums[i] == nums[i - 1]:  #compare each number with its left neighbor
                return True
        return False

#2nd Solution Logic: sorting puts equal values side by side, so one pass comparing neighbors finds any duplicate.
#- Time: O(n log n)  the sort dominates.
#- Space: O(1)  no new structures, but it reorders the caller's array.

# 2nd Solution Follow ups:
# Q: What's the downside of sorting here?
# A: It mutates the caller's array and costs O(n log n), and copying first would cost O(n) space.


# ======================================================================================================
#9. Contains Duplicate II (LC 219) - Fixed
# ======================================================================================================

#1. Restate the problem
#"So we're given an array and an integer k, and we need to return True if there are two equal numbers whose indices are at most k apart."

#2. Clarifying questions
#Is memory a concern? (A sliding window set only holds k elements while a full map holds up to n.)
#Could this be a stream where I only see one element at a time? (Both approaches still work online.)
#Are the values plain ints, or arbitrary objects? (They'd need to be hashable for the set or map.)

#3. Strategy/method, trade offs
#Pattern: This is a nearby-duplicate problem: only the last k elements can form a valid matching pair with the current value, so keep that range in a set.
#- Alternatives I considered: Use a hash map from value to its latest index in O(n) time and O(n) space. Brute force checks the next k positions for each value in O(n * k) time.
#- I'm going with: Use a sliding-window set. Check whether nums[r] is already present, add it if not, then remove nums[r - k] once it falls outside the allowed distance.
#- Why it fits: Any matching value still inside the set is at most k indices away; values older than that can no longer make a valid pair.
#- Trade off: O(n) time and O(min(n, k)) space; the set uses less memory than the last-seen map when k is much smaller than n.

#4. Edge cases
#k = 0 -> an index can't pair with itself, so False (the window is emptied right after each add).
#Duplicates farther apart than k -> not valid, the old copy already left the window.
#No duplicates at all -> False.

#PSEUDOCODE
# FUNCTION containsNearbyDuplicate(nums, k):
#     window = empty set                                             # holds only the last k elements, nothing older matters
#     FOR r from 0 to len(nums) - 1:
#         IF nums[r] in window: RETURN True                          # an equal value inside the window is within k positions
#         add nums[r] to window                                      # remember it so later elements can match against it
#         IF r >= k: remove nums[r - k]                              # window has k + 1 elements, so the oldest one falls out
#     RETURN False                                                   # never found a nearby pair

#1st solution- Fixed Window Set (nums fixed: your version used `a`, and had a duplicate `return False`)
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        # Time: O(n), Space: O(min(n, k))
        window = set() #initialize an empty set to track elements in the current window
        for r in range(len(nums)): #iterate through the array using r as the right pointer
            if nums[r] in window: #check if current element already exists in the window
                return True #return True if duplicate is found
            window.add(nums[r]) #add the new right element to the window
            if r >= k: #check if the window has exceeded the allowed index distance
                window.remove(nums[r-k]) #remove the old left element falling outside the allowed distance
        return False #return False if no nearby duplicates are found

# 1st Solution Logic:
# The window always holds the last k elements, so any duplicate inside it is within k positions. After adding nums[r], once r >= k the oldest element nums[r-k] drops out, keeping the window at k elements.
# Tracing [1,2,3,1], k=3: window {1}, {1,2}, {1,2,3}, then 1 is already in the window -> True.

#- Time: O(n)  each element is added and removed once.
#- Space: O(min(n, k))  the window never holds more than k elements.

# 1st Solution Follow ups:
# Q: Why is removing nums[r - k] always safe?
# A: A duplicate in the window would have already returned True, so every value in it is unique and nums[r - k] is definitely there.
# Q: Why r >= k and not r > k?
# A: After adding index r the window holds r + 1 elements, so once r reaches k it has k + 1 and the oldest must go.
#
# Potential interview follow up- Contains Duplicate III (LC 220): values within valueDiff of each other AND indices within indexDiff?
# Yes. Bucket idea: split values into buckets of width valueDiff + 1, so two numbers in the SAME bucket are automatically close enough.
# Only the two neighboring buckets could hold a close number, and I check those by actual difference.
# I keep at most indexDiff elements in the buckets (sliding window), so this is O(n) time. A balanced BST / sorted container is the O(n log k) alternative.
class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int, valueDiff: int) -> bool:
        # Time: O(n), Space: O(min(n, indexDiff))
        if valueDiff < 0 or indexDiff <= 0:  #negative tolerances can never be satisfied
            return False
        width = valueDiff + 1  #bucket width: two numbers in the same bucket differ by at most valueDiff
        buckets = {}  #bucket id -> the one number currently stored in it (a second one would already have returned True)
        for i, num in enumerate(nums):
            b = num // width  #which bucket this number belongs to. Floor division keeps negatives in the correct bucket
            if b in buckets:  #same bucket already occupied -> difference is guaranteed <= valueDiff
                return True
            if b - 1 in buckets and abs(num - buckets[b - 1]) <= valueDiff:  #left neighbor bucket might be close enough, check the real difference
                return True
            if b + 1 in buckets and abs(num - buckets[b + 1]) <= valueDiff:  #same check for the right neighbor
                return True
            buckets[b] = num  #store the current number in its bucket
            if i >= indexDiff:  #window is too wide now
                del buckets[nums[i - indexDiff] // width]  #remove the number that just fell more than indexDiff behind us
        return False

#2nd Solution- Hash Map of Last Seen Index
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # Time: O(n), Space: O(n)
        last_seen = {}  #num -> the most recent index we saw it at
        for i, num in enumerate(nums):
            if num in last_seen and i - last_seen[num] <= k:  #seen before AND the distance between the two indices is within k
                return True
            last_seen[num] = i  #overwrite with the newest index: the latest copy is always the closest one to any future duplicate
        return False

#2nd Solution Logic: only the nearest earlier copy matters, so keeping just the last index per value is enough. One distance check settles it.
#- Time: O(n)  single pass.
#- Space: O(n)  up to n distinct values stored.

# 2nd Solution Follow ups:
# Q: Window set or this map, which would you pick?
# A: The window set when k is much smaller than n, since memory is O(k). The map is simpler and doesn't care about k.
