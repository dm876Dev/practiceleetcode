#MONOTONIC STACK / PREFIX SUM - Solutions
#Stack idea: a stack follows last-in-first-out, so it's the natural tool for "match the most recent thing" (brackets) and "undo the latest group" (duplicates).
#Monotonic stack idea: keep the stack in sorted order (always increasing or always decreasing). Each element is pushed once and popped once, so the whole pass is O(n), not O(n^2).
#Prefix sum idea: store the running total up to each index (or the running product), so any "everything before / after / between" question is answered in O(1) instead of re-adding.
#Every solution below includes its own imports, so each one can be copied and run on its own.
#Layout for every problem: restate -> clarifying questions -> pattern + alternatives + choice + trade off -> edge cases -> (pseudocode if complex) ->
#1st solution -> logic recap -> time/space -> short follow ups -> 2nd solution the same way.


# ======================================================================================================
#1. Product of Array Except Self (LC 238)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array, and I need to return a new array where each spot holds the product of every OTHER element,
# in O(n) time and without using division."

#2. Clarifying questions
#Can I modify the input array, or does it have to stay untouched? (It doesn't change my approach, but I shouldn't assume I can reuse it.)
#Will single elements get updated and the answer requested again and again? (Then recomputing in O(n) each time is wasteful, and a segment tree would fit better.)

#3. Strategy/method, trade offs
#Pattern: Prefix / suffix products, the prefix sum pattern with multiplication ("answer at i depends on everything left and right" signal).
#Why it fits: Each answer needs the product on both sides of its index, and running products let me calculate those sides in two passes.
#- Alternatives I considered: dividing the total product by nums[i] is banned and breaks on zeros, separate prefix and suffix arrays cost O(n) extra space, and nested loops are O(n^2).
#- I'm going with two passes on the output list because it's O(n) time and O(1) extra space.
#- Trade off: two passes, and a little harder to read than the three array version.

#4. Edge cases
#One zero -> only the zero's index gets a nonzero product. Two or more zeros -> everything is 0. No special handling needed, because there's no division.
#Negative numbers -> signs just carry through the products.
#Two elements [a, b] -> [b, a].

#1st solution- Prefix then Suffix in the Output List (O(1) extra space)
from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(1) extra (the output list doesn't count)
        n = len(nums)
        res = [1] * n  #res[i] will end up holding the product of everything except nums[i]
        prefix = 1  #running product of everything to the LEFT of the current index
        for i in range(n):
            res[i] = prefix  #store the product of all elements before i
            prefix *= nums[i]  #then include nums[i] for the next index
        suffix = 1  #running product of everything to the RIGHT of the current index
        for i in range(n - 1, -1, -1):  #walk from the right end back to the start
            res[i] *= suffix  #multiply in the product of all elements after i
            suffix *= nums[i]  #then include nums[i] for the index on its left
        return res

# 1st Solution Logic:
# - answer[i] = (product of everything left of i) * (product of everything right of i).
# - Pass 1 (left to right): store the running left product in res[i], then multiply nums[i] into it.
# - Pass 2 (right to left): multiply the running right product into res[i], then multiply nums[i] into it.
# Tracing [1,2,3,4]: after pass 1 res = [1,1,2,6]. Pass 2 (suffix 1,4,12,24): res = [24,12,8,6].

#- Time: O(n)  Two simple passes over the array.
#- Space: O(1)  Only two running products, the output list isn't counted as extra.

# Interview follow ups on the 1st solution:
#
# Q: Why not divide the total product by nums[i]?
# A: The problem bans it, and zeros break it (division by zero, or a wrong answer for the zero's own index).
#
# Q: What if elements get updated often?
# A: Use a segment tree over the products (point update and "product of everything except i" query) instead of recomputing in O(n).

#2nd Solution- Separate Prefix and Suffix Arrays (the clear version)
from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        n = len(nums)
        left = [1] * n  #left[i] = product of everything before i
        right = [1] * n  #right[i] = product of everything after i
        for i in range(1, n):
            left[i] = left[i - 1] * nums[i - 1]  #previous left product times the element just before i
        for i in range(n - 2, -1, -1):
            right[i] = right[i + 1] * nums[i + 1]  #next right product times the element just after i
        return [left[i] * right[i] for i in range(n)]  #product of both sides

# 2nd Solution Logic:
# - Build left[i] (product before i) and right[i] (product after i) as two full arrays.
# - The answer at each index is left[i] * right[i].
# - It's the same idea as the 1st solution, just with the two running products stored instead of reused.

#- Time: O(n)  Three passes, each linear.
#- Space: O(n)  The left and right arrays each hold n products.

# Interview follow ups on the 2nd solution:
#
# Q: How do you cut the extra space?
# A: Write the left products straight into the output list, then sweep from the right with one running suffix variable (the 1st solution).


# ======================================================================================================
#2. Valid Parentheses (LC 20)
# ======================================================================================================

#1. Restate the problem
#"So we're given a string of brackets ( ) [ ] { }, and I need to return True if every opening bracket is closed by the same type, in the correct order."

#2. Clarifying questions
#Do you want just True/False, or also the index of the first mismatch? (A stack gives the index for free.)
#Should the bracket pairs be configurable, like adding < >? (I'd keep them in a dictionary so it's a one line change.)
#Could the string be huge or streamed? (The stack works one character at a time and can exit at the first mismatch.)

#3. Strategy/method, trade offs
#Pattern: Stack ("match the most recent opener" signal, nested last in first out).
#Why it fits: The most recently opened bracket must be the first one closed, which is exactly the stack's last-in, first-out order.
#- Alternatives I considered: repeatedly deleting "()", "[]", "{}" is O(n^2), and counters per bracket type can't catch wrong order like "([)]".
#- I'm going with the stack because it's one pass, O(n).
#- Trade off: O(n) space in the worst case, like a string of only openers.

#4. Edge cases
#Closing bracket first, like ")" -> the stack is empty, so False.
#Leftover openers, like "((" -> the stack isn't empty at the end, so False.
#Wrong order, like "([)]" -> top of the stack doesn't match, so False.
#Odd length -> can never be balanced, so False right away.

#1st solution- Stack with a Closing -> Opening Map
from typing import List

class Solution:
    def isValid(self, s: str) -> bool:
        # Time: O(n), Space: O(n)
        if len(s) % 2:  #an odd number of characters can never pair up
            return False
        pairs = {")": "(", "]": "[", "}": "{"}  #each closing bracket -> the opener it must match
        stack = []  #openers still waiting for their closer
        for ch in s:
            if ch in pairs:  #a closing bracket
                if not stack or stack[-1] != pairs[ch]:  #nothing to close, or the most recent opener is the wrong type
                    return False
                stack.pop()  #matched, remove the opener
            else:  #an opening bracket
                stack.append(ch)
        return not stack  #valid only if every opener got closed

# 1st Solution Logic:
# - Push every opener. For every closer, the top of the stack must be its matching opener, so pop it. Otherwise return False.
# - A closer with an empty stack, or the wrong opener on top, means invalid.
# - At the end the stack must be empty, anything left is an unclosed opener.
# Tracing "{[]}": push {, push [, ] matches [ -> pop, } matches { -> pop. Stack empty -> True.

#- Time: O(n)  Each character is pushed or popped at most once.
#- Space: O(n)  The stack can hold every opener, like in "((((".

# Interview follow ups on the 1st solution:
#
# Q: Why a stack and not just counters?
# A: Counters can't catch wrong ORDER. "([)]" has balanced counts but is invalid, the stack catches it because the top is the wrong type.
#
# Q: What if the string has other characters?
# A: Skip anything that isn't a bracket (neither a key in pairs nor an opener).

#2nd Solution- Repeatedly Delete Matched Pairs (baseline)
class Solution:
    def isValid(self, s: str) -> bool:
        # Time: O(n^2), Space: O(n)
        while "()" in s or "[]" in s or "{}" in s:  #keep going while a matched pair sits side by side
            s = s.replace("()", "").replace("[]", "").replace("{}", "")  #remove every adjacent pair
        return s == ""  #valid only if everything cancelled

# 2nd Solution Logic:
# - A valid string always has an innermost pair like "()" side by side, so delete all adjacent pairs and repeat.
# - If the string shrinks to empty, it was valid, if it gets stuck with leftovers, it wasn't.
# - It's easy to write, but each pass scans the whole string.

#- Time: O(n^2)  Each pass is O(n), and nesting like "((((...))))" needs up to n / 2 passes.
#- Space: O(n)  Each replace builds a new string.

# Interview follow ups on the 2nd solution:
#
# Q: How do you speed it up?
# A: Use a stack, which does all the deletions in a single pass.


# ======================================================================================================
#3. Min Stack (LC 155)
# ======================================================================================================

#1. Restate the problem
#"So I need to design a stack that supports push, pop, top, and getting the minimum element, with every operation in O(1) time."

#2. Clarifying questions
#Can the values be any comparable type, or only ints? (The min logic only needs comparison.)
#Does it need to be thread safe? (If so, I'd wrap each method in a lock.)
#Is memory tight? (Storing a min with every entry roughly doubles memory, and the second solution stores fewer.)

#3. Strategy/method, trade offs
#Pattern: Stack with auxiliary state ("O(1) minimum alongside push and pop" signal).
#Why it fits: Storing the minimum so far with each value means the current minimum is always available at the top, even after a pop.
#- Alternatives I considered: scanning for the min on every getMin is O(n), a second stack of only minimums uses less space, and encoded differences in one stack are hard to read and can overflow.
#- I'm going with (value, min so far) pairs because it's the simplest and every operation is O(1).
#- Trade off: O(n) extra space, which the two stack version reduces when new minimums are rare.

#4. Edge cases
#Duplicate minimums (push 2, push 2, pop) -> the min must still be 2.
#Popping the current min -> the previous min comes back.
#Single element -> it's both top and min.

#1st solution- One Stack of (value, current min)
class MinStack:
    # Time: O(1) for every operation, Space: O(n)
    def __init__(self):
        self.stack = []  #each entry is (value, minimum of the stack up to and including this entry)

    def push(self, val: int) -> None:
        current_min = min(val, self.stack[-1][1]) if self.stack else val  #the new min is the smaller of val and the previous min
        self.stack.append((val, current_min))

    def pop(self) -> None:
        self.stack.pop()  #the entry carried its own min, so the previous min is automatically back on top

    def top(self) -> int:
        return self.stack[-1][0]  #the value of the last entry

    def getMin(self) -> int:
        return self.stack[-1][1]  #the min stored with the last entry

# 1st Solution Logic:
# - Every entry remembers the minimum of everything at or below it in the stack.
# - push: the new min is min(val, previous entry's min).
# - pop just removes the entry, which exposes the previous entry and its saved min. getMin reads the top entry's min.
# Tracing push 5, push 3, push 7: entries (5,5), (3,3), (7,3). getMin = 3. pop -> top is (3,3), getMin = 3. pop -> getMin = 5.

#- Time: O(1)  Every operation touches only the top of the stack.
#- Space: O(n)  Each entry stores two numbers.

# Interview follow ups on the 1st solution:
#
# Q: Can you use less space?
# A: Yes, the 2nd solution only stores a new minimum when it appears. (A one stack trick stores value - min differences with a single min variable, but it's fiddly and can overflow, so I'd only mention it.)
#
# Q: How would you add getMax?
# A: Store a (value, min, max) triple the same way.

#2nd Solution- Two Stacks (second one only tracks minimums)
class MinStack:
    # Time: O(1) for every operation, Space: O(n) worst case, less when minimums are rare
    def __init__(self):
        self.stack = []  #all the values
        self.min_stack = []  #only the values that were a new (or tied) minimum when pushed

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:  #<= so a duplicate of the min is tracked too
            self.min_stack.append(val)

    def pop(self) -> None:
        if self.stack.pop() == self.min_stack[-1]:  #removing the current min, so drop it from the min stack too
            self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]  #the top of the min stack is always the current minimum

# 2nd Solution Logic:
# - Keep a second stack that only receives a value when it's less than or equal to the current minimum.
# - The top of the min stack is always the current min.
# - When I pop a value equal to the top of the min stack, I pop the min stack as well.
# Tracing push 2, push 2: min_stack = [2,2]. pop -> min_stack = [2], getMin is still 2.

#- Time: O(1)  Each operation does a constant number of stack operations.
#- Space: O(n)  Worst case (values pushed in decreasing order) both stacks hold n values, otherwise the min stack is smaller.

# Interview follow ups on the 2nd solution:
#
# Q: Why <= and not <?
# A: With duplicates, popping one copy of the min must not lose the other copy. Using < would drop the min too early.


# ======================================================================================================
#4. Next Greater Element I (LC 496)
# ======================================================================================================

#1. Restate the problem
#"So nums1 is a subset of nums2, and for each value in nums1 I need the first GREATER value to its right in nums2, or -1 if there isn't one."

#2. Clarifying questions
#Will I be queried many times with different nums1 lists against the same nums2? (Then I build the next-greater map once and reuse it.)
#Is nums1 usually much smaller than nums2? (If it's tiny, scanning per query could beat processing all of nums2.)
#Is nums2 streamed or fully available? (The stack works one element at a time, so it handles a stream.)

#3. Strategy/method, trade offs
#Pattern: Monotonic decreasing stack + hash map ("next greater element to the right" signal).
#Why it fits: Values waiting for a greater element stay in decreasing order, so each new larger value resolves all smaller values at the top.
#- Alternatives I considered: brute force, finding each value in nums2 and scanning right, is O(n * m).
#- I'm going with the stack because each element is pushed once and popped once, so the total is O(n + m).
#- Trade off: O(m) extra space, and I process all of nums2 even when nums1 is small.

#4. Edge cases
#No greater element to the right -> -1.
#Value is the last element of nums2 -> -1.
#nums2 strictly decreasing -> every answer is -1. Strictly increasing -> each answer is the next element.

#PSEUDOCODE
# FUNCTION nextGreaterElement(nums1, nums2)
#     next_greater = {} #value -> its next greater element
#     stack = [] #values still waiting for a greater element, kept in decreasing order
#     FOR EACH num IN nums2
#         WHILE stack is not empty AND top of stack < num
#             next_greater[pop(stack)] = num #num is the first greater value to the right of what we popped
#         PUSH num ONTO stack
#     RETURN [next_greater.get(x, -1) FOR EACH x IN nums1] #anything left on the stack never found a greater value

#1st solution- Monotonic Decreasing Stack + Map
from typing import List

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n + m), Space: O(m)
        next_greater = {}  #value in nums2 -> its next greater element
        stack = []  #values still waiting for their next greater element, decreasing from bottom to top
        for num in nums2:
            while stack and stack[-1] < num:  #num is bigger than the waiting values on top, so it's their answer
                next_greater[stack.pop()] = num
            stack.append(num)  #num now waits for its own next greater element
        return [next_greater.get(x, -1) for x in nums1]  #values still on the stack never found one, so -1

# 1st Solution Logic:
# - Walk nums2 left to right with a stack of values that are still waiting for a greater value.
# - The stack stays decreasing, so when num arrives, it's greater than every smaller value on top, and those values' answer is num. Pop them and record it.
# - Push num to wait for its own answer. Whatever remains at the end has no greater element.
# - Then each nums1 value is just a map lookup.
# Tracing nums2 = [1,3,4,2]: 1 waits. 3 pops 1 (1 -> 3). 4 pops 3 (3 -> 4). 2 waits. End: 4 and 2 have no answer -> -1.

#- Time: O(n + m)  Each element of nums2 is pushed once and popped at most once, then nums1 is a pass of O(1) lookups.
#- Space: O(m)  The stack and map hold up to m values.

# Interview follow ups on the 1st solution:
#
# Q: Why a decreasing stack?
# A: The waiting values are kept in decreasing order, so the smallest ones are on top, and a bigger incoming number can resolve them all at once.
#
# Q: What if the array is circular (Next Greater Element II)?
# A: Loop over 2n indexes using i % n, and only push indexes during the first lap:
class Solution:
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        n = len(nums)
        res = [-1] * n
        stack = []  #indexes waiting for a greater value
        for i in range(2 * n):  #two laps so every element can see the ones before it
            num = nums[i % n]
            while stack and nums[stack[-1]] < num:
                res[stack.pop()] = num
            if i < n:  #only push during the first lap
                stack.append(i)
        return res
#
# Q: Which other problems use this pattern?
# A: Daily Temperatures, Largest Rectangle in Histogram, Stock Span.

#2nd Solution- Brute Force Scan
from typing import List

class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n * m), Space: O(1) besides the output
        res = []
        for x in nums1:
            i = nums2.index(x)  #where x sits in nums2
            answer = -1
            for j in range(i + 1, len(nums2)):  #scan to its right
                if nums2[j] > x:  #the first greater value
                    answer = nums2[j]
                    break
            res.append(answer)
        return res

# 2nd Solution Logic:
# - For each value in nums1, find it in nums2 and scan right until something bigger appears.
# - If the scan ends with nothing bigger, the answer is -1.

#- Time: O(n * m)  Finding the value and scanning can each take up to m steps, for each of the n queries.
#- Space: O(1)  No extra structures besides the output.

# Interview follow ups on the 2nd solution:
#
# Q: When is this fine?
# A: When nums1 is tiny, or when memory is extremely tight. Otherwise the stack version wins.


# ======================================================================================================
#5. Remove All Adjacent Duplicates in String II (LC 1209)
# ======================================================================================================

#1. Restate the problem
#"So we're given a string and a number k, and I need to repeatedly remove groups of k equal adjacent letters, until no more can be removed, and return the result."

#2. Clarifying questions
#Is the string streamed, or fully available? (The stack handles one character at a time.)
#Should I return a new string, or modify a char list in place? (Python strings are immutable, so in place means a list of characters.)

#3. Strategy/method, trade offs
#Pattern: Stack of (character, run count) ("remove the latest group, removals can cascade" signal).
#Why it fits: The stack keeps the current adjacent runs together, and popping a completed run exposes the previous run so later characters can join it.
#- Alternatives I considered: repeatedly scanning and deleting groups is O(n^2 / k), two pointers in place with a counts array is the same O(n), and recursion is harder to follow.
#- I'm going with the stack of runs because it's one pass, and popping a run exposes the earlier one so cascades happen for free.
#- Trade off: O(n) space, the two pointer version is the in place alternative.

#4. Edge cases
#String shorter than k, or no run reaches k -> returned unchanged.
#Cascades, like "deeedbbcccbdaa" with k = 3 -> "aa", because removing "ccc" joins "bb" and "b".
#Everything removed -> empty string.

#PSEUDOCODE
# FUNCTION removeDuplicates(s, k)
#     stack = [] #each entry is [character, how many in a row]
#     FOR EACH ch IN s
#         IF stack is not empty AND top's character == ch THEN
#             top's count += 1 #the run gets longer
#             IF top's count == k THEN pop the top #a full group of k, remove it
#         ELSE
#             PUSH [ch, 1] ONTO stack #a new run starts
#     RETURN join(character * count FOR EACH entry IN stack)

#1st solution- Stack of [char, count]
from typing import List

class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        # Time: O(n), Space: O(n)
        stack = []  #each entry is [character, length of its current run]
        for ch in s:
            if stack and stack[-1][0] == ch:  #same letter as the last run, so the run grows
                stack[-1][1] += 1
                if stack[-1][1] == k:  #a full group of k equal letters
                    stack.pop()  #remove the whole group in one step
            else:
                stack.append([ch, 1])  #a different letter starts a new run
        return "".join(ch * count for ch, count in stack)  #rebuild the string from the surviving runs

# 1st Solution Logic:
# - Keep runs of equal letters on the stack with their lengths.
# - A matching letter grows the top run, and when it reaches k the whole run is popped.
# - Popping exposes the previous run, so a later letter can continue it, that's how cascades work.
# Tracing "abbbaca", k = 3: a, the b run grows to 3 and is popped, the next a joins the first a (run 2), then c, a -> "aaca".

#- Time: O(n)  Each character is handled once, with O(1) stack work.
#- Space: O(n)  The stack can hold a run for every distinct neighbor, up to n.

# Interview follow ups on the 1st solution:
#
# Q: Why does the cascade work without rescanning?
# A: Popping a run puts the earlier run back on top with its count intact, so the next matching letter extends it, and it can be removed in the same pass.
#
# Q: What about the k = 2 version (Remove All Adjacent Duplicates I)?
# A: Same code with k = 2, or a simple stack of characters where a matching top is popped.

#2nd Solution- Two Pointers In Place with a Counts Array
from typing import List

class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        # Time: O(n), Space: O(n) for the char list and counts
        chars = list(s)  #a list so we can overwrite in place
        counts = [0] * len(chars)  #counts[w] = length of the run that ends at write position w
        write = 0  #next spot to write, everything before it is the kept string
        for read in range(len(chars)):  #read scans every character
            chars[write] = chars[read]  #copy the current character into the kept area
            if write > 0 and chars[write - 1] == chars[write]:  #same as the kept letter before it
                counts[write] = counts[write - 1] + 1  #extend the run
            else:
                counts[write] = 1  #new run
            if counts[write] == k:  #a full group
                write -= k  #move write back to erase the group
            write += 1  #advance to the next spot
        return "".join(chars[:write])  #the kept part is the answer

# 2nd Solution Logic:
# - `write` marks the end of the kept string, and `counts` stores the run length ending at each kept position.
# - Each character is copied to `write`, and its count is the previous kept count + 1 if it matches the previous kept letter, else 1.
# - When a count reaches k, I move `write` back by k, which erases the group, then the normal write += 1 moves on.
# Tracing "aabbb", k = 3: a(1), a(2), b(1), b(2), b(3) -> write goes back 3 -> kept "aa".

#- Time: O(n)  One pass, each character is written once.
#- Space: O(n)  The char list and counts array both have n entries.

# Interview follow ups on the 2nd solution:
#
# Q: Why use this over the stack?
# A: It's the in place style that some interviewers ask for. The complexity is the same, the stack version is simpler to explain.


# ======================================================================================================
#6. Subarray Sum Equals K (LC 560)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a number k, and I need to count how many contiguous subarrays add up to k."

#2. Clarifying questions
#Will I be asked this for many different k values on the same array? (Then I compute the prefix sums once and reuse them.)
#Is the data a stream? (The prefix map approach works one element at a time.)
#Could the COUNT of subarrays overflow a 32-bit int? (An array of n zeros with k = 0 has n * (n + 1) / 2 subarrays, which matters in Java or C++.)

#3. Strategy/method, trade offs
#Pattern: Prefix sum + hash map ("count contiguous subarrays with sum k" signal, negatives allowed).
#Why it fits: A subarray sums to k when the current prefix sum minus an earlier prefix sum equals k, so I can count matching earlier sums in a map.
#- Alternatives I considered: brute force over every start and end is O(n^2), and a sliding window only works when all numbers are positive.
#- I'm going with prefix sum + map because it handles negatives and zeros in one O(n) pass.
#- Trade off: O(n) space for the map.

#4. Edge cases
#Negatives and zeros -> fine, no window to shrink.
#Subarray starting at index 0 -> that's why the map starts with {0: 1}.
#Repeated prefix sums (zeros) -> store COUNTS, each earlier match is a different subarray.

#PSEUDOCODE
# FUNCTION subarraySum(nums, k)
#     prefix_count = {0: 1} #the empty prefix has sum 0, seen once
#     running = 0, res = 0
#     FOR EACH num IN nums
#         running += num #prefix sum up to this index
#         res += prefix_count[running - k] #each earlier prefix exactly k behind us is a valid subarray ending here
#         prefix_count[running] += 1 #record this prefix AFTER checking
#     RETURN res

#1st solution- Prefix Sum + Hash Map
from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Time: O(n), Space: O(n)
        prefix_count = {0: 1}  #prefix sum -> how many times we've seen it. {0: 1} = the empty prefix, so subarrays starting at index 0 count
        running = 0  #sum of everything from index 0 to the current index
        res = 0  #number of subarrays summing to k
        for num in nums:
            running += num  #extend the prefix
            res += prefix_count.get(running - k, 0)  #each earlier prefix equal to (running - k) means the stretch from there to here sums to k
            prefix_count[running] = prefix_count.get(running, 0) + 1  #record this prefix AFTER the check
        return res

# 1st Solution Logic:
# - sum(i..j) = prefix[j] - prefix[i - 1], so a subarray ending at j sums to k when an earlier prefix equals prefix[j] - k.
# - Keep a map of prefix sum -> how many times it appeared, seeded with {0: 1}.
# - At each index, add the count of (running - k) to the answer, then record the current running sum.
# Tracing [1,2,3], k = 3: running 1 (need -2, none), 3 (need 0, seen once -> 1), 6 (need 3, seen once -> 2). Answer 2.

#- Time: O(n)  One pass with O(1) average map operations.
#- Space: O(n)  In the worst case every prefix sum is different.

# Interview follow ups on the 1st solution:
#
# Q: Why seed the map with {0: 1}?
# A: It represents the empty prefix. Without it, subarrays that start at index 0 would never be counted.
#
# Q: Why not a sliding window?
# A: With negatives or zeros the sum doesn't change in one direction, so I can't tell when to shrink the window.
#
# Q: What about the LONGEST subarray with sum k?
# A: Store the FIRST index of each prefix sum instead of a count, and maximize i - first_index[running - k].

#2nd Solution- Brute Force with a Running Sum
from typing import List

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Time: O(n^2), Space: O(1)
        res = 0
        for start in range(len(nums)):  #every possible starting index
            total = 0  #sum of the subarray from start to the current end
            for end in range(start, len(nums)):  #extend one element at a time
                total += nums[end]
                if total == k:  #no break, later zeros/negatives can bring it back to k
                    res += 1
        return res

# 2nd Solution Logic:
# - For every start index, extend the end one element at a time while keeping a running total.
# - Count each time the total equals k.

#- Time: O(n^2)  Every start/end pair is visited once, each in O(1) thanks to the running total.
#- Space: O(1)  Just a couple of counters.

# Interview follow ups on the 2nd solution:
#
# Q: How do you get it to O(n)?
# A: Replace the inner loop with a lookup of an earlier matching prefix sum in a hash map (the 1st solution).


# ======================================================================================================
#7. Sum of Distances (LC 2615)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array, and for each index i I need the sum of |i - j| over every OTHER index j that holds the same value, or 0 if there are none."

#2. Clarifying questions
#Could the distance sums exceed 32 bits? (With n near 10^5 the sums reach about 5 * 10^9, so Java or C++ need a 64-bit type.)
#Are there usually lots of repeated values, or mostly distinct ones? (Mostly distinct means most answers are 0, and brute force might even pass.)
#Is memory tight, so storing the index list for every value matters? (The second solution avoids the index lists.)

#3. Strategy/method, trade offs
#Pattern: Group by value + prefix sums over each group's sorted indexes ("sum of distances to equal values" signal).
#Why it fits: Grouping gives the matching indexes in order, and prefix sums let me calculate total distance to the left and right without comparing every pair.
#- Alternatives I considered: brute force over every pair is O(n^2), too slow at 10^5, and a two pass running count and sum per value gets the same O(n) without index lists.
#- I'm going with grouped prefix sums because each element costs O(1) and the left and right formulas are explicit.
#- Trade off: O(n) space for the groups, and the formula takes care to get right.

#4. Edge cases
#All values distinct -> all zeros.
#All values equal -> every element pairs with every other.
#Single element -> [0].

#PSEUDOCODE
# FUNCTION distance(nums)
#     groups = map of value -> list of indexes where it appears (in increasing order)
#     FOR EACH idx_list IN groups #idx_list has m indexes, total = sum of them
#         prefix = 0 #sum of the indexes BEFORE position p in this list
#         FOR p, i IN idx_list
#             left = i * p - prefix #p earlier indexes: p copies of i minus their sum
#             right = (total - prefix - i) - i * (m - p - 1) #later indexes: their sum minus (m - p - 1) copies of i
#             res[i] = left + right
#             prefix += i

#1st solution- Group Indexes + Prefix Sums
from collections import defaultdict
from typing import List

class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        groups = defaultdict(list)  #value -> indexes where it appears, already in increasing order
        for i, num in enumerate(nums):
            groups[num].append(i)
        res = [0] * len(nums)
        for idx in groups.values():  #each group is independent
            m = len(idx)  #how many times this value appears
            total = sum(idx)  #sum of all its indexes
            prefix = 0  #sum of the indexes BEFORE position p inside the group
            for p, i in enumerate(idx):  #p is the position in the group, i is the real index
                left = i * p - prefix  #each of the p earlier indexes is i - earlier, so p copies of i minus their sum
                right = (total - prefix - i) - i * (m - p - 1)  #the later indexes: their sum minus (m - p - 1) copies of i
                res[i] = left + right
                prefix += i  #include i for the next position
        return res

# 1st Solution Logic:
# - Group indexes by value. Inside a group the indexes are sorted, so distances to the left are i - earlier and to the right are later - i.
# - Left total = p * i - (sum of earlier indexes). Right total = (sum of later indexes) - (count of later) * i.
# - A running prefix sum of the group's indexes gives both sums in O(1).
# Tracing [1,3,1,1,2]: value 1 has indexes [0,2,3]. For index 2 (p=1): left = 2*1 - 0 = 2, right = (3) - 2*1 = 1 -> 3.

#- Time: O(n)  Grouping is one pass, and every element does O(1) work in its group.
#- Space: O(n)  The groups store every index once.

# Interview follow ups on the 1st solution:
#
# Q: Why is this not O(n^2) even with all values equal?
# A: The prefix sum replaces summing over the other indexes, so each element costs O(1) regardless of how many copies there are.
#
# Q: Any overflow concern?
# A: Sums reach about n^2 / 2, so use 64-bit ints in Java or C++. Python is fine.

#2nd Solution- Two Passes with a Running Count and Sum
from collections import defaultdict
from typing import List

class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        n = len(nums)
        res = [0] * n
        count = defaultdict(int)  #value -> how many indexes of it we've passed so far
        total = defaultdict(int)  #value -> sum of the indexes of it we've passed so far
        for i in range(n):  #left to right: distances to equal values on the LEFT
            v = nums[i]
            res[i] += i * count[v] - total[v]  #count copies of i minus the sum of those earlier indexes
            count[v] += 1
            total[v] += i
        count.clear()
        total.clear()
        for i in range(n - 1, -1, -1):  #right to left: distances to equal values on the RIGHT
            v = nums[i]
            res[i] += total[v] - i * count[v]  #the sum of those later indexes minus count copies of i
            count[v] += 1
            total[v] += i
        return res

# 2nd Solution Logic:
# - Split every distance into "equal values to my left" and "equal values to my right", and handle each in its own pass.
# - Left to right, for each value keep a count and a sum of the indexes seen. Left distances = i * count - sum.
# - Right to left, do the same. Right distances = sum - i * count. Add both into res.
# Tracing [1,3,1,1,2]: left pass gives [0,0,2,4,0], right pass adds [5,0,1,0,0] -> [5,0,3,4,0].

#- Time: O(n)  Two simple passes with O(1) work per element.
#- Space: O(n)  The count and sum maps hold one entry per distinct value.

# Interview follow ups on the 2nd solution:
#
# Q: Which would you choose?
# A: This one when I want less code and no index lists. The grouped version makes the prefix sum idea more explicit.
