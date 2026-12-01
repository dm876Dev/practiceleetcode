# COMBINED FILE: original hash_map_solutions_revised.py + hashmaps (2).py
# Both source files are preserved below; overlapping problems are intentionally retained.

#HASH MAP / HASH SET - Solutions
#Template: hash maps insertion and lookup are both O(1) constant time! TIME COMPLEXITY CONSTANT.
#So the whole idea is trade space for time: store what we've seen so we can look it up later instead of re-scanning.



# ======================================================================================================
#1. Two Sum (LC 1)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a target, and we need to return the indices of the two numbers that add up
# to the target, not the numbers themselves."

#2. Clarifying questions
#Is the array already sorted? (If it is, two pointers gives me O(1) extra space instead of a map.)
#Roughly how large can the array get, and is memory tight? That decides if O(n) extra space for a map is acceptable.
#Will I be searching the same array for many different targets? (Then it's worth building the map once up front.)

#3. Strategy/method, trade offs
#Pattern: This is a complement lookup problem: for each number, find whether target - num has already appeared.
#- Alternatives: Brute force checks every pair in O(n^2) time and O(1) space. Sorting + two pointers takes O(n log n) time; if the input is already sorted, it takes O(n) time, but returning original indices requires keeping their positions.
#- I'm going with: Use a one-pass hash map storing each number with its index. For every num, compute complement = target - num and check if we've already seen it. If yes, return the two indices; if not, store the current num and keep going.
#- Why it fits: The map turns the search for the partner into an O(1) average lookup, and storing the index lets us return indices rather than values.
#- Trade off: O(n) time and O(n) space. The map uses extra memory, but reduces the brute-force O(n^2) search to one pass.

#4. Edge cases
#Duplicates like [3,3] target 6 -> works because we check the map BEFORE storing the current number, so we never pair a number with itself.
#Negative numbers or zeros -> still works, complement math doesn't care about signs.
#Exactly 2 numbers -> the only pair is the answer.

#1st solution- One Pass Hash Map
from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Time: O(n), Space: O(n)
        num_to_index = {}  #maps each number we've visited -> its index, so we can look up a partner later in O(1)
        for i, num in enumerate(nums):  #enumerate hands us the index i and the value num at the same time
            complement = target - num  #the exact number we'd need to pair with num to hit the target

            if complement in num_to_index:  #O(1) lookup: did we already pass the number that completes this one?
                return [num_to_index[complement], i]  #yes, so the earlier index comes from the map and the current one is i

            num_to_index[num] = i  #no partner yet, so save this number + index for a future number to find
        return []  #only reached if the loop finishes with no pair, sits OUTSIDE the loop on purpose

# 1st Solution Logic:
# Start with an empty map, it will hold every number we've already walked past (number -> its index).
# Walk the array left to right. For the current number, work out its complement: target - num.
# Look the complement up in the map. If it's there, its partner is somewhere to the LEFT, so return [that index, i].
# If it's not there, store the current number and its index, so a later number can find it.
# We look BEFORE we store, so a number can never pair with itself.
# Everything LEFT of i is in the map, and no pair in there sums to target, otherwise we would have already returned.
# Tracing [2,7,11,15], target 9: i=0 num=2, complement 7 not in map -> store {2:0}. i=1 num=7, complement 2 is in map -> return [0,1].

#- Time: O(n)  one pass, each lookup and insert is O(1).
#- Space: O(n)  worst case we store almost every number before finding the pair.

# 1st Solution Follow ups:
# Q: Why check the map before storing?
# A: So a number can never pair with itself, which is why [3,3] with target 6 still works.
# Q: Why store the index and not just a set?
# A: Because we have to return indices, and a set only tells me the partner exists.
#
# Potential interview follow up- What if the array is sorted, or I need O(1) extra space?
# Yes. Sorted array -> two pointers: l at the start, r at the end. If the sum is too small move l right, too big move r left.
# If the array ISN'T sorted but they want indices back, I have to sort (value, original index) pairs first, which costs O(n log n)
# time and O(n) space to hold the pairs, so it only truly wins on space when the input is already sorted.
from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Time: O(n log n) for the sort (O(n) if already sorted), Space: O(n) for the pairs
        pairs = sorted((num, i) for i, num in enumerate(nums))  #sort by value but keep each value's ORIGINAL index attached so we can return it
        l, r = 0, len(pairs) - 1  #two pointers: smallest value on the left, largest on the right
        while l < r:  #stop when they meet, no pair left to try
            s = pairs[l][0] + pairs[r][0]  #pairs[x][0] is the value, [1] is the original index
            if s == target:
                return [pairs[l][1], pairs[r][1]]  #return the ORIGINAL indices, not the sorted positions
            elif s < target:
                l += 1  #sum too small, only moving the left pointer up can make it bigger
            else:
                r -= 1  #sum too big, only moving the right pointer down can make it smaller
        return []

#2nd Solution- Brute Force (baseline, trade space for time the other way)
from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Time: O(n^2), Space: O(1)
        for i in range(len(nums)):  #pick the first number of the pair
            for j in range(i + 1, len(nums)):  #pick the second, starting at i + 1 so we never reuse the same element or repeat a pair
                if nums[i] + nums[j] == target:  #check this pair against the target
                    return [i, j]
        return []

# 2nd Solution Logic:
# Pick a first number with i, then pick a second number with j, where j always starts at i + 1.
# Starting j after i means we never reuse the same element and never check the same pair twice.
# Add nums[i] + nums[j]. If it equals target, return both indices right away.
# When j runs out, move i forward by one and try again with the new first number.
# Every pair is tried exactly once, so if a valid pair exists we are guaranteed to find it.
#- Time: O(n^2)  every pair is checked.
#- Space: O(1)  no extra structures.

# 2nd Solution Follow ups:
# Q: When would you use brute force?
# A: When n is tiny or I need constant space, and it's handy to check the map version against.


# ======================================================================================================
#2. Subarray Sum Equals K (LC 560)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a number k, and we need to count how many contiguous subarrays add up to k,
# not return the subarrays themselves."

#2. Clarifying questions
#Will I be asked this for many different k values on the same array? (Then I build the prefix sums once and reuse them.)
#Is the data a stream where I can't see the whole array up front? (The prefix map approach still works one element at a time.)
#Is O(n) extra memory fine, or do I need to stay at O(1)? (That decides map vs brute force.)

#3. Strategy/method, trade offs
#Pattern: This is a prefix-sum counting problem: count how many earlier prefix sums are exactly k less than the current running sum.
#- Alternatives: Brute force checks every start/end pair in O(n^2) time and O(1) space. A sliding window uses O(n) time and O(1) space, but only works when all numbers are strictly positive; negatives break the window's predictable movement.
#- I'm going with: Keep a running sum and a hash map of prefix sum -> frequency. At each index, add count[running - k] to the answer, then record the current running sum. Start the map with {0: 1} so subarrays beginning at index 0 are counted.
#- Why it fits: A subarray ending here sums to k exactly when an earlier prefix sum equals running - k. Storing frequencies counts every possible earlier starting point, including repeated prefix sums.
#- Trade off: O(n) time and O(n) space. The map uses extra memory, but avoids checking every possible subarray and works with negative numbers.

#4. Edge cases
#Negatives and zeros -> handled, since we count prefix sums instead of shrinking a window.
#Subarray starting at index 0 -> that's why prefix_count starts as {0: 1}.
#Same prefix sum repeating (zeros in the array) -> we store COUNTS not just presence, so every earlier match is counted.
#Single element equal to k -> counts as one subarray.

#PSEUDOCODE
# FUNCTION subarraySum(nums, k):
#     prefix_count = {0: 1}          # empty prefix has sum 0, seen once
#     running = 0, res = 0
#     FOR each num in nums:
#         running += num             # prefix sum up to this index
#         res += prefix_count[running - k]   # each earlier prefix that's exactly k behind us is a valid subarray ending here
#         prefix_count[running] += 1         # record this prefix AFTER checking, for future indices
#     RETURN res

#1st solution- Prefix Sum Hash Map
from typing import List
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Time: O(n), Space: O(n)
        prefix_count = {0: 1}  #prefix sum -> how many times we've seen it. {0: 1} = the "empty prefix" so subarrays starting at index 0 still get counted
        running = 0  #sum of everything from index 0 up to the current index
        res = 0  #how many subarrays summing to k we've found
        for num in nums:
            running += num  #extend the prefix to include the current number
            res += prefix_count.get(running - k, 0)  #each earlier prefix equal to (running - k) means the stretch between it and here sums to exactly k. .get(..., 0) = zero matches if never seen
            prefix_count[running] = prefix_count.get(running, 0) + 1  #record this prefix AFTER the check, otherwise k = 0 would count an empty subarray
        return res

# 1st Solution Logic:
# Keep running = the sum of everything from index 0 up to the current number, and prefix_count = how many times each running sum has appeared.
# Start prefix_count with {0: 1}. That's the empty prefix, so subarrays that start at index 0 get counted.
# For each number, add it to running.
# A subarray ending here sums to k when some EARLIER prefix equals running - k, because sum(i..j) = prefix[j] - prefix[i-1].
# So look up running - k in prefix_count and add that count to res. Each match is one valid subarray ending here.
# Only AFTER the lookup, record the current running sum. Recording first would let k = 0 match itself and count an empty subarray.
# Tracing [1,2,3], k=3: running=1, need -2, none. running=3, need 0 -> seen once, res=1 ([1,2]). running=6, need 3 -> seen once, res=2 ([3]).

#- Time: O(n)  single pass, O(1) lookups and inserts.
#- Space: O(n)  the map can hold up to n distinct prefix sums.

# 1st Solution Follow ups:
# Q: Why start the map with zero mapped to one?
# A: That's the empty prefix, so subarrays starting at index zero still get counted.
# Q: Why store counts, and why insert after the lookup?
# A: The same prefix can show up many times and each one is a separate start. Inserting first would count an empty subarray when k is zero.
#
# Potential interview follow up- What if every number is positive? Can we do better on space?
# Yes. With all positives the subarray sum only grows when we extend right and only shrinks when we move the left side in,
# so a sliding window works with O(1) space. It breaks the moment there are negatives or zeros, because the sum is no longer monotonic.
from typing import List
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # ONLY valid when every number is strictly positive. Time: O(n), Space: O(1)
        l = 0  #left edge of the window
        window = 0  #sum of nums[l..r], the current window
        res = 0
        for r in range(len(nums)):  #r is the right edge, grows every iteration
            window += nums[r]  #pull the new number into the window
            while window > k and l <= r:  #window is too big, so shrink from the left until it fits (l <= r avoids going past r)
                window -= nums[l]  #drop the leftmost number out of the sum
                l += 1  #and move the left edge in
            if window == k:  #strictly positive numbers mean at most one left edge works for this right edge
                res += 1
        return res

#2nd Solution- Brute Force (running sum from every start)
from typing import List
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # Time: O(n^2), Space: O(1)
        res = 0  #count of valid subarrays
        for start in range(len(nums)):  #try every possible starting index
            total = 0  #sum of the subarray from start to the current end, reset for each new start
            for end in range(start, len(nums)):  #extend the subarray one element at a time
                total += nums[end]  #running total so we don't re-add from scratch (that would be O(n^3))
                if total == k:
                    res += 1  #no break: later zeros/negatives could bring the sum back to k again
        return res

# 2nd Solution Logic:
# Pick a start index and set total to 0 for it.
# Extend the end one element at a time, adding nums[end] to total, so we never re-add from scratch.
# Every time total equals k, add 1 to res. No break, later zeros or negatives can bring the sum back to k.
# When the end reaches the end of the array, move to the next start and reset total.
# Every start/end pair is checked once.
#- Time: O(n^2)  every start/end pair.
#- Space: O(1)  just counters.

# 2nd Solution Follow ups:
# Q: Why no break when the total passes k?
# A: Negatives or zeros can bring the sum back down to k later.


# ======================================================================================================
#3. Valid Anagram (LC 242)
# ======================================================================================================

#1. Restate the problem
#"So we're given two strings, and we need to return True if one is a rearrangement of the other, meaning same letters
# with the same counts."

#2. Clarifying questions
#Is it case sensitive, is 'A' the same as 'a'? And do spaces/punctuation count as characters? ("dormitory" vs "dirty room")
#Is it only a-z or could it be unicode? (Decides a size 26 array vs a hash map.)
#Is memory tight? (That decides count map vs sorting in place.)

#3. Strategy/method, trade offs
#Pattern: This is a character-frequency comparison problem: two strings are anagrams when every character appears the same number of times in both.
#- Alternatives: Sorting both strings and comparing takes O(n log n) time and O(n) space in Python. Comparing sets is not enough because sets discard repeated-character counts.
#- I'm going with: First check that the lengths match. Then use a hash map to add 1 for every character in s and subtract 1 for every character in t. If every final count is zero, the strings are anagrams.
#- Why it fits: Matching characters cancel each other out, and any nonzero count shows that one string has more occurrences of that character.
#- Trade off: O(n) time and O(1) space for a fixed 26-letter alphabet, or O(k) space for k distinct characters with Unicode. The map uses memory, but improves on sorting's O(n log n) time.

#4. Edge cases
#Different lengths -> return False right away.
#Same letters, different counts ("aab" vs "abb") -> counts catch it, a plain set comparison would not.
#Both empty -> True.

#1st solution- Hash Map Count
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Time: O(n), Space: O(1) for 26 letters
        if len(s) != len(t):  #anagrams must use exactly the same number of letters, so different lengths can never match
            return False
        count = {}  #char -> net count (+1 for each time it's in s, -1 for each time it's in t)
        for c in s:
            count[c] = count.get(c, 0) + 1  #.get(c, 0) gives 0 if we haven't seen c yet, then add one
        for c in t:
            count[c] = count.get(c, 0) - 1  #subtract, a matching letter in t cancels one from s
        for val in count.values():
            if val != 0:  #anything not zero means one string had more of that letter than the other
                return False
        return True  #every letter cancelled out perfectly

# 1st Solution Logic:
# If the lengths are different, return False right away, anagrams use exactly the same number of letters.
# Make an empty count map. Loop through s and add 1 to each letter's count.
# Loop through t and subtract 1 from each letter's count. A matching letter in t cancels one from s.
# A letter whose count ends at 0 appeared the same number of times in both strings.
# Check every count. If any isn't 0, one string had more of that letter, so return False.
# If every count is 0, everything cancelled out, return True.
# Tracing "anagram" vs "nagaram": a:3, n:1, g:1, r:1, m:1 from s, then t cancels each one -> all zero -> True.

#- Time: O(n)  one pass over each string plus at most 26 map entries.
#- Space: O(1)  at most 26 keys for lowercase letters (O(k) if unicode).

# 1st Solution Follow ups:
# Q: Why not just compare sets?
# A: Sets throw away counts, so "aab" and "abb" would wrongly match.
# Q: Can you exit early?
# A: Yes, count s, then decrement for t and return False the moment a count goes below zero.
#
# Potential interview follow up- What if the inputs contain unicode characters?
# Yes. The 26 slot array breaks, but the hash map version doesn't care what the characters are, it just stores whatever key it sees.
# So I'd stick with the dict (or Counter(s) == Counter(t)), space becomes O(k) where k is the number of distinct characters.
from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Time: O(n), Space: O(k) distinct characters
        return Counter(s) == Counter(t)  #Counter builds a char -> count dict, and == compares every key and its count

#2nd Solution- Sorting
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Time: O(n log n), Space: O(n) in Python since sorted() makes a new list
        return sorted(s) == sorted(t)  #sorted() turns each string into a sorted list of chars, anagrams become identical lists

# 2nd Solution Logic:
# Sort the letters of s, then sort the letters of t.
# Anagrams have the same letters with the same counts, so after sorting they become the exact same list.
# Compare the two sorted lists. Equal means True, different means False.
# Lists of different lengths are never equal, so no separate length check is needed.
#- Time: O(n log n)  the sort dominates.
#- Space: O(n)  sorted() builds new lists (O(1) only if you could sort in place in another language).

# 2nd Solution Follow ups:
# Q: When is sorting the better choice?
# A: When I want the shortest, obviously correct code, or can sort in place for constant space.

#3rd Solution- Fixed 26 Slot Array (same idea as the map, faster constant)
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Time: O(n), Space: O(1)
        if len(s) != len(t):
            return False
        count = [0] * 26  #slot 0 = 'a', slot 1 = 'b' ... slot 25 = 'z', no hashing needed
        for a, b in zip(s, t):  #zip walks both strings together, one char from each per step
            count[ord(a) - ord("a")] += 1  #ord gives the char's code, minus ord("a") maps a->0 ... z->25. s adds
            count[ord(b) - ord("a")] -= 1  #t subtracts at its own letter's slot
        return all(c == 0 for c in count)  #all() is True only if every slot is zero, meaning perfect cancellation



# ======================================================================================================
#4. Group Anagrams (LC 49)
# ======================================================================================================

#1. Restate the problem
#"So we're given a list of strings, and we need to group together the ones that are anagrams of each other, and the
# groups can come back in any order."

#2. Clarifying questions
#Should words inside each group stay in their original input order, or is any order fine?
#Is the comparison case sensitive, and can there be non-letter characters? (Decides whether a 26 slot count key even works.)
#Are the words very long compared to the list length? (That decides sorted key O(k log k) vs count key O(k) per word.)

#3. Strategy/method, trade offs
#Pattern: This is a grouping-by-signature problem: words belong in the same group when they produce the same character-count signature.
#- Alternatives: Use sorted(word) as the key, which is simpler but takes O(k log k) per word. Across n words, that is O(n * k log k) time.
#- I'm going with: Use a hash map where the KEY is a tuple of 26 character counts and the VALUE is the list of words with that key. Count each word's letters, convert the count array to a tuple, and add the word to that group.
#- Why it fits: Anagrams have identical character counts, so they produce the same tuple and automatically go into the same group.
#- Trade off: O(n * k) time and O(n * k) space, where n is the number of words and k is the maximum word length. The count key avoids sorting every word, at the cost of building a 26-slot signature.

#4. Edge cases
#Empty string -> key is all zeros, grouped alone or with other empties.
#Single word -> one group.
#No anagrams at all -> every word is its own group.

#PSEUDOCODE
# FUNCTION groupAnagrams(strs):
#     groups = map of key -> list of words
#     FOR each word in strs:
#         count = array of 26 zeros
#         FOR each char in word: count[char's position in alphabet] += 1
#         key = tuple(count)             # lists can't be dict keys, tuples can
#         groups[key].append(word)       # same letters -> same key -> same group
#     RETURN all the lists in groups

#1st solution- Count Tuple as Key
from collections import defaultdict
from typing import List
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Time: O(n * k), Space: O(n * k)
        groups = defaultdict(list)  #count tuple -> list of words with that count. defaultdict(list) auto-creates an empty list for a new key so we skip the "if key not in" check
        for word in strs:
            count = [0] * 26  #fresh letter tally for this word, one slot per letter a-z
            for c in word:
                count[ord(c) - ord("a")] += 1  #ord(c) - ord("a") maps a->0 ... z->25, bump that letter's slot
            groups[tuple(count)].append(word)  #lists can't be dict keys because they're mutable, tuples can, so convert. Same counts -> same key -> same group
        return list(groups.values())  #we only need the grouped lists, not the keys

# 1st Solution Logic:
# Make a map from fingerprint -> list of words. The fingerprint is the word's letter counts.
# For each word, make a 26 slot count array and add 1 to the slot of every letter (a is slot 0, z is slot 25).
# Turn the array into a tuple. Lists can't be dict keys, tuples can.
# Append the word to the list for that tuple. Anagrams have the same counts, so they land in the same list.
# At the end, return all the lists in the map.
# Tracing ["eat","tea","tan"]: "eat" and "tea" both give the same tuple, "tan" gives a different one -> [["eat","tea"],["tan"]].

#- Time: O(n * k)  n words, each scanned once at length k, building the key is O(k).
#- Space: O(n * k)  we store every word in the map, plus a 26 slot key per group.

# 1st Solution Follow ups:
# Q: Why a tuple for the key and not a list?
# A: Dict keys have to be hashable, and lists are mutable but tuples are not.
# Q: Count key versus sorted key?
# A: Count is linear per word and sorted is k log k, so count wins on long words.
#
# Potential interview follow up- What if the words can contain unicode / any characters, not just a-z?
# Yes. The 26 slot count breaks, so I'd go with the sorted key (works for any character), or key on a tuple of sorted
# (char, count) pairs which is O(k) per word without sorting the whole word: tuple(sorted(Counter(word).items())).
from collections import defaultdict, Counter
from typing import List
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Time: O(n * k) hashing + sorting only DISTINCT chars, Space: O(n * k)
        groups = defaultdict(list)
        for word in strs:
            key = tuple(sorted(Counter(word).items()))  #Counter -> (char, count) pairs, sorted so the order is canonical. Works for any character
            groups[key].append(word)
        return list(groups.values())

#2nd Solution- Sorted Word as Key
from collections import defaultdict
from typing import List
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Time: O(n * k log k), Space: O(n * k)
        groups = defaultdict(list)  #sorted-letters string -> list of words that share it
        for word in strs:
            groups["".join(sorted(word))].append(word)  #sorted(word) gives a list of chars in order, "".join glues it back into a string. "eat","tea","ate" all become "aet"
        return list(groups.values())

# 2nd Solution Logic:
# Make a map from sorted-letters -> list of words.
# For each word, sort its letters and join them back into a string. "eat", "tea" and "ate" all become "aet".
# Use that string as the key and append the word to its list.
# Anagrams sort to the same string, so they end up in the same list. Return all the lists.
#- Time: O(n * k log k)  sorting each word costs k log k.
#- Space: O(n * k)  all words stored plus the sorted keys.

# 2nd Solution Follow ups:
# Q: Why join the sorted letters?
# A: Sorted gives a list, which can't be a key, so I join it into a string. It works for any characters.


# ======================================================================================================
#5. Majority Element (LC 169)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array, and we need to return the element that appears more than n/2 times."

#2. Clarifying questions
#Am I allowed to modify the input array, or does it have to stay untouched? (Decides sorting in place.)
#Is memory tight, do I need O(1) extra space?
#Could the elements be something other than ints, like strings or objects? (They'd need to be hashable for the map.)

#3. Strategy/method, trade offs
#Pattern: This is a frequency-threshold problem: find the value whose count becomes greater than half the array length.
#- Alternatives: Sorting and taking the middle element takes O(n log n) time and O(1) extra space if sorting in place. Boyer-Moore voting takes O(n) time and O(1) space.
#- I'm going with: Use a hash map of counts. Walk through the array, increment each number's count, and return as soon as a count exceeds n // 2.
#- Why it fits: The majority element appears more than half the time, so its count must cross the threshold while we scan the array.
#- Trade off: O(n) time and O(n) space. The map is straightforward but uses extra memory; Boyer-Moore is the better follow-up when constant space is required.

#4. Edge cases
#Single element -> that's the majority.
#All same element -> returns on the first time count passes n // 2.
#Majority barely above half like [2,2,1,1,2] -> still works since > n/2 is strict.

#1st solution- Hash Map Count
from typing import List
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n)
        counts = {}  #num -> how many times we've seen it so far
        half = len(nums) // 2  #majority means appearing STRICTLY more than this many times. // is integer division
        for num in nums:
            counts[num] = counts.get(num, 0) + 1  #bump this number's count (starting from 0 if it's new)
            if counts[num] > half:  #the moment a count passes the threshold it must be the majority, so we can stop early
                return num

# 1st Solution Logic:
# Make a counts map and set half = len(nums) // 2. A majority has to appear MORE than this many times.
# Go through the array, adding 1 to the current number's count.
# The moment a number's count passes half, it's the majority. Return it, no need to see the rest.
# Tracing [3,2,3]: half = 1. 3 -> count 1, 2 -> count 1, 3 -> count 2 > 1 -> return 3.

#- Time: O(n)  one pass, O(1) per update.
#- Space: O(n)  worst case many distinct numbers stored before the majority shows up.

# 1st Solution Follow ups:
# Q: Why strictly greater than n over two?
# A: Majority means more than half, so exactly half doesn't count.
# Q: What if there's no majority?
# A: It's guaranteed here, otherwise I'd use Boyer-Moore with a second pass to verify.
#
# Potential interview follow up- What if the majority element might NOT exist?
# Yes. Boyer-Moore only gives a candidate, so I add a second pass that counts the candidate and checks count > n // 2,
# returning None (or -1) if it fails. Still O(n) time and O(1) space.
from typing import List, Optional
class Solution:
    def majorityElementMaybe(self, nums: List[int]) -> Optional[int]:
        # Time: O(n), Space: O(1)
        candidate, count = None, 0
        for num in nums:  #first pass: exact same Boyer-Moore voting to get a candidate
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        return candidate if nums.count(candidate) > len(nums) // 2 else None  #second pass: nums.count() verifies the candidate REALLY has more than half, otherwise no majority exists

#2nd Solution- Sorting
from typing import List
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Time: O(n log n), Space: O(1) if sorted in place (Python's sort uses up to O(n) internally)
        nums.sort()  #sorts the caller's list in place, equal values end up grouped together
        return nums[len(nums) // 2]  #the majority takes up more than half the array, so no matter where its block sits it must cover the middle index

# 2nd Solution Logic:
# Sort the array, so equal values end up grouped together.
# The majority appears more than half the time, so its group is longer than n / 2.
# A group that long can't fit entirely in the left half or entirely in the right half, so it has to cover the middle.
# So whatever sits at index n // 2 is the majority, return it.
#- Time: O(n log n)  the sort.
#- Space: O(1) extra from our side, but it modifies the caller's array.

# 2nd Solution Follow ups:
# Q: What if I can't modify the input?
# A: I'd sort a copy, but that costs linear space, so Boyer-Moore is better.

#3rd Solution- Boyer-Moore Voting (the O(1) space one)
#PSEUDOCODE
# FUNCTION majorityElement(nums):
#     candidate = None, count = 0
#     FOR each num in nums:
#         IF count == 0: candidate = num      # nothing left to cancel, pick a new candidate
#         IF num == candidate: count += 1     # a vote for the candidate
#         ELSE: count -= 1                    # a vote against cancels one vote for it
#     RETURN candidate                        # majority outnumbers all others combined, so it survives the cancelling
from typing import List
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        candidate = None  #current guess for the majority element
        count = 0  #how many "net votes" the candidate has (votes for it minus votes against it)
        for num in nums:
            if count == 0:
                candidate = num  #all earlier votes cancelled out, so start fresh with the current number as the guess
            count += 1 if num == candidate else -1  #same as candidate = +1 vote, different = -1 vote (cancels one)
        return candidate  #the majority has more than half the votes, so it can't be fully cancelled and is what's left

# 3rd Solution Logic:
# Keep a candidate and a count (its net votes). Both start empty.
# For each number: if count is 0, make this number the new candidate, all earlier votes have cancelled out.
# If the number equals the candidate, count goes up by 1. If it's different, count goes down by 1, a vote against cancels a vote for.
# Every drop cancels a pair of DIFFERENT numbers, and the majority has more than half the votes, so it can't be fully cancelled.
# When the loop ends, the candidate is the majority.
# Tracing [2,2,1,1,1,2,2]: cand 2 (1), 2 (2), 1 (1), 1 (0), 1 -> new cand 1 (1), 2 (0), 2 -> new cand 2 (1) -> return 2.
#- Time: O(n)  single pass.
#- Space: O(1)  two variables.


# ======================================================================================================
#6. Contains Duplicate II (LC 219)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array and an integer k, and we need to return True if there are two equal numbers whose indices
# are at most k apart."

#2. Clarifying questions
#Is memory a concern? (A sliding window set only holds k elements while a full map holds up to n.)
#Could this be a stream where I only see one element at a time? (Both approaches still work online.)
#Can k be larger than the array length? (Then it just reduces to the plain contains duplicate problem.)

#3. Strategy/method, trade offs
#Pattern: This is a nearby-duplicate problem: determine whether the same value appears again within k indices.
#- Alternatives: A sliding-window set takes O(n) time and O(min(n, k)) space. Brute force checks the next k positions for each index, taking O(n * k) time and O(1) space.
#- I'm going with: Use a hash map of value -> most recent index. For each num, check whether it has appeared and whether the index gap is <= k. Then update its stored index.
#- Why it fits: The most recent occurrence is always the closest previous match, so if that index is more than k away, every older occurrence is too far away as well.
#- Trade off: O(n) time and O(n) space. The map stores the latest index for each value; a sliding-window set is preferable when reducing memory to O(k) matters.

#4. Edge cases
#k = 0 -> a gap of 0 is impossible between different indices, so False.
#Duplicates farther apart than k -> not valid, we keep going and update the index.
#No duplicates at all -> False.

#1st solution- Hash Map of Last Seen Index
from typing import List
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # Time: O(n), Space: O(n)
        last_seen = {}  #num -> the most recent index we saw it at
        for i, num in enumerate(nums):
            if num in last_seen and i - last_seen[num] <= k:  #seen before AND the distance between the two indices is within k
                return True
            last_seen[num] = i  #overwrite with the newest index: the latest copy is always the closest one to any future duplicate
        return False

# 1st Solution Logic:
# Make a map last_seen: number -> the most recent index we saw it at.
# For each index i and number: if the number is in last_seen AND the gap i - last_seen[num] is at most k, return True.
# Either way, overwrite last_seen[num] with i. The newest copy is always the closest one to any future duplicate.
# Only the nearest earlier copy matters, so one index per value is enough.
# Tracing [1,2,3,1], k=3: 1 stored at 0, then at i=3 the gap is 3 - 0 = 3 <= 3 -> True.

#- Time: O(n)  single pass.
#- Space: O(n)  up to n distinct values stored.

# 1st Solution Follow ups:
# Q: Why overwrite the index even when the duplicate was too far?
# A: The newest copy is always the closest one to anything that comes later.
# Q: Why less than or equal to k?
# A: The problem says at most k apart, so exactly k counts.
#
# Potential interview follow up- Contains Duplicate III (LC 220): values within valueDiff of each other AND indices within indexDiff?
# Yes. Bucket idea: split values into buckets of width valueDiff + 1, so two numbers in the SAME bucket are automatically close enough.
# Only the two neighboring buckets could hold a close number, and I check those by actual difference.
# I keep at most indexDiff elements in the buckets (sliding window), so this is O(n) time. A balanced BST / sorted container is the O(n log k) alternative.
from typing import List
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

#2nd Solution- Sliding Window Set (keeps space at O(k))
#PSEUDOCODE
# FUNCTION containsNearbyDuplicate(nums, k):
#     window = empty set                    # holds only the last k elements
#     FOR i from 0 to len(nums) - 1:
#         IF nums[i] in window: RETURN True # a copy within k positions
#         add nums[i] to window
#         IF window size > k: remove nums[i - k]   # the oldest element just fell out of range
#     RETURN False
from typing import List
class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # Time: O(n), Space: O(min(n, k))
        window = set()  #the numbers within the last k positions, nothing older than that matters
        for i, num in enumerate(nums):
            if num in window:  #a copy is already inside the window, so it's within k positions of us
                return True
            window.add(num)  #add the current number so future elements can match against it
            if len(window) > k:  #window now spans k + 1 elements, too wide, the oldest one is more than k away
                window.remove(nums[i - k])  #nums[i - k] is the element that just fell out of range, drop it
        return False

# 2nd Solution Logic:
# Keep a set called window. It holds only the last k numbers.
# For each number: if it's already in the window, there's a copy within k positions, return True.
# Otherwise add it to the window.
# If the window now has more than k numbers, remove nums[i - k], the oldest one. It's too far away to matter anymore.
# The window never holds more than k numbers, so memory stays at O(k).
#- Time: O(n)  each element is added and removed once.
#- Space: O(min(n, k))  the window never holds more than k elements.

# 2nd Solution Follow ups:
# Q: Why is removing nums[i - k] safe?
# A: A duplicate in the window would have already returned True, so every element in it is unique and present.


# ======================================================================================================
#7. Ransom Note (LC 383)
# ======================================================================================================

#1. Restate the problem
#"So we're given a ransom note and a magazine, and we need to return True if the note can be built using letters from
# the magazine, where each magazine letter can only be used once."

#2. Clarifying questions
#Is it case sensitive, and do spaces or punctuation in the note need to be matched by the magazine too?
#Could the characters be unicode? (Decides size 26 array vs hash map.)
#Is the magazine very large compared to the note? (Then counting the note instead of the magazine would save memory.)

#3. Strategy/method, trade offs
#Pattern: This is a character-supply problem: each letter in the note must be matched to a separate available copy in the magazine.
#- Alternatives: Brute force removes each used letter from a magazine list, taking O(n * m) time and O(m) space. Counting the note first can save memory when the magazine is much larger or arrives as a stream.
#- I'm going with: Count every letter in the magazine in a hash map. Then walk the note, check that each letter still has an available count, and subtract 1 when using it. If a count is zero, return False.
#- Why it fits: The map tracks how many copies remain, so a letter cannot be reused and repeated letters are handled correctly.
#- Trade off: O(m + n) time and O(1) space for a fixed 26-letter alphabet, or O(k) for k distinct characters. Counting is linear, instead of repeatedly searching and removing letters.

#4. Edge cases
#Note longer than magazine -> impossible, will fail naturally when a letter runs out.
#Letter in the note never in the magazine -> .get returns 0, so False.
#Letter needed twice but only present once -> the count catches it, a set would not.

#1st solution- Count Magazine Letters
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Time: O(m + n), Space: O(1) for 26 letters
        counts = {}  #letter -> how many copies of it the magazine can still give us
        for c in magazine:
            counts[c] = counts.get(c, 0) + 1  #tally every magazine letter (starting from 0 for a new one)
        for c in ransomNote:
            if counts.get(c, 0) == 0:  #.get(c, 0) covers letters never in the magazine; 0 means we've run out of this letter
                return False
            counts[c] -= 1  #use up one copy so it can't be reused
        return True  #every note letter found a copy

# 1st Solution Logic:
# Count every letter in the magazine. This is our supply of each letter.
# Walk the note one letter at a time. Each letter needs one copy from the supply.
# If the supply for that letter is 0 (or it never appeared), return False, we've run out.
# Otherwise subtract 1 from that letter's supply, that copy is now used up.
# If we get through the whole note, every letter found a copy, return True.
# Tracing note "aa", magazine "aab": a:2, b:1. First a -> 1 left, second a -> 0 left, done -> True.

#- Time: O(m + n)  one pass over the magazine, one over the note.
#- Space: O(1)  at most 26 keys.

# 1st Solution Follow ups:
# Q: Why count the magazine and walk the note?
# A: So I can fail fast the moment a letter runs out.
# Q: Why not compare sets?
# A: Sets ignore how many copies of a letter we need.
#
# Potential interview follow up- What if the magazine is huge or comes as a stream, or the characters are unicode?
# Yes. The dict approach already handles unicode. For a huge magazine I count the NOTE instead (it's small), then stream the magazine
# once, decrementing as I see needed letters, and return True the moment every needed count hits 0. Memory is then O(note letters).
from collections import Counter
class Solution:
    def canConstructStream(self, ransomNote: str, magazine_chunks) -> bool:
        # magazine_chunks yields pieces of the magazine (e.g. lines read from a file)
        # Time: O(m + n), Space: O(distinct letters in the note)
        need = Counter(ransomNote)  #only the small note is held in memory: letter -> copies still needed
        remaining = len(ransomNote)  #total letters still missing, hits 0 when the note is fully covered
        for chunk in magazine_chunks:
            for c in chunk:
                if need[c] > 0:  #we still need this letter (Counter returns 0 for unknown letters without inserting them)
                    need[c] -= 1
                    remaining -= 1
                    if remaining == 0:  #everything found, no need to read the rest of the magazine
                        return True
        return remaining == 0  #True only for an empty note, otherwise we ran out of magazine

#2nd Solution- Brute Force (remove each letter from the magazine)
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Time: O(n * m), Space: O(m)
        mag = list(magazine)  #strings are immutable in Python, so copy into a list we're allowed to remove from
        for c in ransomNote:
            if c in mag:  #linear scan of the list looking for an unused copy of this letter
                mag.remove(c)  #remove deletes the FIRST match, which "uses up" that copy. Also O(m)
            else:
                return False  #no copy left, can't build the note
        return True

# 2nd Solution Logic:
# Copy the magazine into a list. Strings can't be changed, a list can.
# For each letter in the note, look for a copy of it in the list.
# If it's found, remove that copy so it can't be used again. If not, return False.
# If every note letter was matched, return True.
# Every letter scans the list, which is why this is O(n * m).
#- Time: O(n * m)  each note letter scans the magazine.
#- Space: O(m)  the list copy.

# 2nd Solution Follow ups:
# Q: Why copy the magazine into a list?
# A: Strings are immutable, and scanning and removing for every letter is what makes it n times m.

#3rd Solution- Counter Subtraction (one liner)
from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # Time: O(m + n), Space: O(1) for 26 letters
        return not (Counter(ransomNote) - Counter(magazine))  #Counter subtraction keeps only letters where the note needs MORE than the magazine has. Empty result means nothing is missing, and not (empty) is True



# ======================================================================================================
#8. Contains Duplicate (LC 217)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array, and we need to return True if any value appears at least twice, and False if all are distinct."

#2. Clarifying questions
#Am I allowed to modify or sort the input in place? (That opens up the O(1) space sort approach.)
#Is memory tight, or is O(n) extra space fine?
#Could the data be a stream too big to hold in memory?

#3. Strategy/method, trade offs
#Pattern: This is a duplicate-detection problem: determine whether any value appears more than once.
#- Alternatives: Sorting in place and comparing neighbors takes O(n log n) time and O(1) extra space, but changes the input. Brute force compares every pair in O(n^2) time and O(1) space.
#- I'm going with: Use a hash set. Walk through the array; if a number is already in the set, return True. Otherwise add it and continue.
#- Why it fits: The set remembers every value we've seen and gives O(1) average membership checks, so the first repeated value is detected immediately.
#- Trade off: O(n) time and O(n) space. The set uses extra memory, but reduces the time from O(n^2) brute force or O(n log n) sorting to linear.

#4. Edge cases
#Empty array or single element -> False.
#Duplicate at the very end -> still caught when we reach it.
#All elements identical -> True at the second element.

#1st solution- Hash Set
from typing import List
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Time: O(n), Space: O(n)
        seen = set()  #every number we've visited so far, a set gives O(1) membership checks
        for num in nums:
            if num in seen:  #already visited this exact value, so it's a duplicate
                return True
            seen.add(num)  #first time seeing it, remember it
        return False  #made it through the whole array with no repeats

# 1st Solution Logic:
# Make an empty set called seen.
# For each number: if it's already in seen, we've met this value before, return True.
# Otherwise add it to seen and move on.
# If the loop ends, every value was new, return False.
# Tracing [1,2,3,1]: add 1, 2, 3, then 1 is already in seen -> True.

#- Time: O(n)  one pass, O(1) per lookup and insert.
#- Space: O(n)  worst case all elements distinct so we store all of them.

# 1st Solution Follow ups:
# Q: Why a set and not a list?
# A: List lookups are linear, which would make the whole thing quadratic.
# Q: What if the stream doesn't fit in memory?
# A: Exact needs memory for every distinct value. A Bloom filter is approximate, with only false positives.
#
# Potential interview follow up- Can you do it with O(1) extra space?
# Yes. Sort in place and compare neighbors (2nd solution), that's O(n log n) time and O(1) extra space.
# The trade off is I give up the linear time and I mutate the input. If the values are guaranteed to be in 1..n, I could
# also mark visited values by negating nums[abs(num) - 1] in place, which is O(n) time and O(1) space.
from typing import List
class Solution:
    def containsDuplicateInRange(self, nums: List[int]) -> bool:
        # ONLY valid when every value is in 1..n. Time: O(n), Space: O(1) (mutates nums while running)
        for num in nums:
            idx = abs(num) - 1  #value v "owns" slot v-1, abs() because that slot may already have been negated by an earlier visit
            if nums[idx] < 0:  #slot already negative -> someone already claimed this value -> duplicate
                return True
            nums[idx] = -nums[idx]  #flip the sign to mark "value idx+1 has been seen"
        return False

#2nd Solution- Sorting
from typing import List
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Time: O(n log n), Space: O(1) extra (sorts the caller's array in place)
        nums.sort()  #equal values end up right next to each other
        for i in range(1, len(nums)):  #start at 1 so nums[i - 1] always exists
            if nums[i] == nums[i - 1]:  #compare each number with its left neighbor
                return True
        return False

# 2nd Solution Logic:
# Sort the array, so equal values end up right next to each other.
# Walk from index 1 and compare each number with the one on its left.
# If any pair is equal, return True. If we reach the end, return False.
# Starting at 1 guarantees nums[i - 1] exists.
#- Time: O(n log n)  the sort dominates.
#- Space: O(1)  no new structures, but it reorders the caller's array.

# 2nd Solution Follow ups:
# Q: What's the downside of sorting?
# A: It's n log n and it mutates the input, and copying first costs linear space.

#3rd Solution- One Liner
from typing import List
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Time: O(n), Space: O(n)
        return len(set(nums)) != len(nums)  #building a set drops repeats, so if it's shorter than the original something repeated


# ======================================================================================================
#9. Top K Frequent Elements (LC 347)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array and a number k, and we need to return the k most frequent elements, in any order."

#2. Clarifying questions
#Does the whole array fit in memory, or is it a stream? (That changes the approach completely.)
#Is k usually small compared to the number of distinct values? (Small k favors the heap, k near n favors bucket sort.)
#Do I need the answer sorted by frequency, or is any order fine?

#3. Strategy/method, trade offs
#Pattern: This is a frequency-ranking problem: return the k values with the largest occurrence counts.
#- Alternatives: Sorting the distinct values by frequency takes O(n log n) time. A min heap of size k takes O(n log k) time after counting and is useful when k is small.
#- I'm going with: Count frequencies with a hash map, then use bucket sort. The bucket INDEX is a frequency and its VALUE is the list of numbers with that frequency. Since a number can appear at most n times, make n + 1 buckets. Walk from the highest frequency down and collect k numbers.
#- Why it fits: The frequency range is bounded by n, so placing values into buckets and scanning the buckets avoids sorting the frequencies.
#- Trade off: O(n) time and O(n) space. Buckets use extra memory, but give linear time instead of O(n log n) sorting or O(n log k) heap operations.

#4. Edge cases
#k equals the number of distinct elements -> return all of them.
#Single element -> return it.
#Negative numbers -> fine, they're just dict keys.

#PSEUDOCODE
# FUNCTION topKFrequent(nums, k):
#     count = map of num -> frequency
#     buckets = array of len(nums) + 1 empty lists          # index = frequency
#     FOR each (num, freq) in count: buckets[freq].append(num)
#     res = []
#     FOR freq from len(nums) down to 1:                    # most frequent first
#         FOR each num in buckets[freq]:
#             res.append(num)
#             IF len(res) == k: RETURN res

#1st solution- Bucket Sort
from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time: O(n), Space: O(n)
        count = {}  #num -> how many times it appears
        for num in nums:
            count[num] = count.get(num, 0) + 1

        buckets = [[] for _ in range(len(nums) + 1)]  #index = a frequency, value = list of numbers with that frequency. A number can appear at most len(nums) times so we need len(nums) + 1 slots (index 0 unused). List comprehension so each bucket is its own list
        for num, freq in count.items():
            buckets[freq].append(num)  #drop each number into the bucket matching how often it appears

        res = []
        for freq in range(len(buckets) - 1, 0, -1):  #walk from the highest frequency down to 1 (range stops before 0)
            for num in buckets[freq]:
                res.append(num)  #numbers in higher buckets are more frequent, so they get added first
                if len(res) == k:  #we've collected enough, stop right away
                    return res

# 1st Solution Logic:
# Count how often each number appears (num -> frequency).
# Make n + 1 empty buckets. The bucket index is a frequency, and a number can appear at most n times.
# Put each number into the bucket that matches its frequency.
# Walk the buckets from the highest frequency down to 1, so the most frequent numbers come first.
# Add numbers to the result as you go, and return as soon as you have k.
# Tracing [1,1,1,2,2,3], k=2: count {1:3, 2:2, 3:1}. buckets[3]=[1], buckets[2]=[2], buckets[1]=[3]. Walk from 3 down -> [1, 2].

#- Time: O(n)  counting is O(n), filling buckets is O(distinct), scanning buckets is O(n).
#- Space: O(n)  the count map plus n + 1 buckets.

# 1st Solution Follow ups:
# Q: Why n plus one buckets?
# A: A value can appear from one to n times, so frequency n needs index n, and index zero is unused.
# Q: Why a list comprehension for the buckets?
# A: Multiplying a list of one empty list would share a single list across every bucket.
#
# Potential interview follow up- What if the numbers arrive as a stream or don't fit in memory?
# Yes. I can't keep an exact count for every value, so I use an approximate heavy hitters algorithm: Misra-Gries keeps at most k counters,
# decrementing all of them when a new value doesn't fit, which guarantees any value above n/(k+1) frequency survives.
# Or a Count-Min Sketch (fixed size 2D array of hashed counters) for approximate counts plus a size k heap of current best candidates.
# If it's too big for one machine but still finite, I'd count per partition (MapReduce style), merge the counts, then take top k.
def misra_gries(stream, k):
    # Keeps at most k counters. Any value appearing more than n/(k+1) times is GUARANTEED to still be in the result,
    # but counts are underestimates and some survivors may be false positives, so a second pass is needed to verify.
    # Time: O(n * k) in this simple version, Space: O(k)
    counters = {}  #candidate -> approximate count, never more than k entries
    for x in stream:
        if x in counters:
            counters[x] += 1  #already tracked, bump it
        elif len(counters) < k:
            counters[x] = 1  #there's room, start tracking it
        else:
            for key in list(counters):  #no room: decrement EVERY counter (list() so we can delete while looping)
                counters[key] -= 1
                if counters[key] == 0:
                    del counters[key]  #a counter that hits zero frees a slot
    return counters

#2nd Solution- Min Heap of Size k
import heapq
from collections import Counter
from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time: O(n log k), Space: O(n)
        count = Counter(nums)  #Counter builds the num -> frequency dict for us
        heap = []  #min heap of (frequency, num). Smallest frequency sits on top, so it's the first one evicted
        for num, freq in count.items():
            heapq.heappush(heap, (freq, num))  #heap orders tuples by the first item, so it compares frequencies
            if len(heap) > k:  #more than k candidates, so the weakest has to go
                heapq.heappop(heap)  #pops the smallest frequency
        return [num for freq, num in heap]  #what survives are the k most frequent, we only need the numbers

# 2nd Solution Logic:
# Count the frequencies, then make an empty min heap of (frequency, number).
# Push each number in. The heap keeps the smallest frequency on top.
# If the heap grows past k, pop the top. That's the weakest candidate, it can never be in the top k.
# After every number has been pushed, the heap holds the k most frequent. Return their numbers.
#- Time: O(n log k)  n distinct values at worst, each push/pop costs log k.
#- Space: O(n)  the count map, plus O(k) for the heap.

# 2nd Solution Follow ups:
# Q: Why a min heap for top k?
# A: It keeps the weakest of the current k on top, so evicting is log k.

#3rd Solution- Sort by Frequency (easiest baseline)
from collections import Counter
from typing import List
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Time: O(n log n), Space: O(n)
        count = Counter(nums)
        return [num for num, freq in count.most_common(k)]  #most_common(k) sorts by frequency descending and returns the top k (num, freq) pairs, we keep just num


# ======================================================================================================
#10. First Unique Character in a String (LC 387)
# ======================================================================================================

#1. Restate the problem
#"So we're given a string, and we need to return the INDEX of the first character that appears only once, or -1 if there isn't one."

#2. Clarifying questions
#Is the string fully available up front, or does it arrive as a stream? (A stream needs a different structure, see the follow up.)
#Is it case sensitive, and could it contain unicode? (Decides a size 26 array vs a hash map.)
#Is the string so large that two passes over it matters, like reading from disk?

#3. Strategy/method, trade offs
#Pattern: This is a frequency-then-order problem: find the first character in the original string whose total count is exactly one.
#- Alternatives: Brute force checks each character against the rest of the string, taking O(n^2) time and O(1) space. A single frequency pass alone is not enough because we still need the first unique character's original position.
#- I'm going with: Use two passes. First count every character in a hash map. Then walk the original string left to right and return the first index whose character has count 1.
#- Why it fits: The count map tells us which characters are unique, and the second pass over the original string preserves their original order.
#- Trade off: O(n) time and O(1) space for a fixed 26-letter alphabet, or O(k) space for k distinct characters. The map uses memory but avoids repeated scans of the string.

#4. Edge cases
#All characters repeat -> return -1.
#Unique char is the last one -> found on the second pass.
#Single character -> index 0.

#1st solution- Two Pass Count
class Solution:
    def firstUniqChar(self, s: str) -> int:
        # Time: O(n), Space: O(1) for 26 letters
        count = {}  #char -> how many times it appears in the whole string
        for c in s:
            count[c] = count.get(c, 0) + 1

        for i, c in enumerate(s):  #loop over the STRING (not the map) so we go in original order and hit the first unique one first
            if count[c] == 1:  #appears exactly once in the whole string
                return i
        return -1  #every character repeats

# 1st Solution Logic:
# Pass 1: loop through the string and count how many times each character appears.
# Pass 2: loop through the string again, in order, with its index.
# Return the first index whose character has a count of 1. That's the leftmost unique character.
# If pass 2 finds none, every character repeats, so return -1.
# We can't know a character is unique until we've seen the whole string, which is why we need two passes.
# Tracing "leetcode": l:1, e:3, t:1, c:1, o:1, d:1. First pass over the string hits 'l' at index 0 with count 1 -> return 0.

#- Time: O(n)  two linear passes.
#- Space: O(1)  at most 26 keys.

# 1st Solution Follow ups:
# Q: Why loop over the string in pass two and not the map?
# A: The answer is a position, and walking the string guarantees left to right order.
#
# Potential interview follow up- What if the string is a stream and I need the first unique character at any moment?
# Yes. I keep a count map plus a queue (deque) of characters in arrival order. On every query I pop from the front of the queue while the
# front character's count is above 1, because it's no longer unique. Whatever is at the front is the answer. Each char enters and leaves the queue once, so it's amortized O(1).
from collections import deque
from typing import Optional
class FirstUniqueChar:
    # add: amortized O(1), firstUnique: amortized O(1), Space: O(k) distinct characters
    def __init__(self):
        self.count = {}  #char -> how many times it has arrived so far
        self.queue = deque()  #characters in arrival order, deque lets us pop from the front in O(1)

    def add(self, c: str) -> None:
        self.count[c] = self.count.get(c, 0) + 1  #update the running count
        self.queue.append(c)  #remember its arrival order (duplicates get cleaned out lazily later)

    def firstUnique(self) -> Optional[str]:
        while self.queue and self.count[self.queue[0]] > 1:  #the front char has repeated, so it can never be the answer again
            self.queue.popleft()  #discard it and check the next one
        return self.queue[0] if self.queue else None  #whatever is left at the front is the first unique char, None if the queue emptied

#2nd Solution- Store First Index, Mark Repeats (only one pass over the string)
#PSEUDOCODE
# FUNCTION firstUniqChar(s):
#     first = map of char -> index of its first occurrence, or -1 once it repeats
#     FOR i, c in s:
#         IF c in first: first[c] = -1     # seen before, no longer unique
#         ELSE: first[c] = i               # first time, remember where
#     RETURN the smallest index in first that is not -1, else -1
class Solution:
    def firstUniqChar(self, s: str) -> int:
        # Time: O(n), Space: O(1) for 26 letters
        first = {}  #char -> index where it first appeared, or -1 once we've seen it a second time
        for i, c in enumerate(s):
            first[c] = -1 if c in first else i  #already in the map means a repeat, so poison it with -1. Otherwise record this index
        candidates = [idx for idx in first.values() if idx != -1]  #keep only indices of chars that never repeated
        return min(candidates) if candidates else -1  #the smallest surviving index is the FIRST unique character

# 2nd Solution Logic:
# Make a map first: character -> index of its first appearance.
# Loop through the string once. If the character is already in the map, set its value to -1, it repeated. Otherwise store its index.
# Afterwards, the values that aren't -1 are the indices of characters that appeared exactly once.
# Return the smallest of those indices, or -1 if there are none.
#- Time: O(n)  one pass over the string, then at most 26 values to scan.
#- Space: O(1)  at most 26 keys.

# 2nd Solution Follow ups:
# Q: Why use negative one as the marker?
# A: Valid indices are zero or more, so it can't clash with a real position.


# ======================================================================================================
#11. Intersection of Two Arrays (LC 349)
# ======================================================================================================

#1. Restate the problem
#"So we're given two arrays, and we need to return the values that appear in both, each value only once, in any order."

#2. Clarifying questions
#Are the arrays already sorted? (If so, two pointers gives O(1) extra space.)
#Is one array much smaller than the other? (Then I put the smaller one in the set to save memory.)
#Can I modify or sort the input arrays, or do they need to stay untouched?

#3. Strategy/method, trade offs
#Pattern: This is a set-intersection problem: return the distinct values that appear in both arrays.
#- Alternatives: Sorting both arrays and using two pointers takes O(n log n + m log m) time. It can use less extra space if the arrays can be sorted in place, but it changes their order.
#- I'm going with: Put nums1 in a set, then walk nums2 and add every value that is also in the first set to a result set. Convert the result set to a list at the end.
#- Why it fits: Set membership is O(1) on average, and using a result set automatically removes duplicates from the output.
#- Trade off: O(n + m) time and O(n + m) space, including the input set and result set. The extra memory avoids sorting and gives linear-time membership checks.

#4. Edge cases
#No overlap -> empty list.
#Duplicates in the inputs -> result set dedupes them.
#One array empty -> empty result.

#1st solution- Hash Set
from typing import List
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n + m), Space: O(n + m)
        set1 = set(nums1)  #set drops duplicates and gives O(1) membership lookups
        res = set()  #also a set so a value shared by both only gets recorded once
        for num in nums2:
            if num in set1:  #the value exists in both arrays
                res.add(num)
        return list(res)  #problem wants a list back, not a set

# 1st Solution Logic:
# Put nums1 into a set. It removes duplicates and gives O(1) lookups.
# Make an empty result set.
# Go through nums2. If a number is in the first set, it exists in both arrays, so add it to the result set.
# The result is a set, so a shared value is only recorded once. Convert it to a list and return.
# Tracing [1,2,2,1] and [2,2]: set1 = {1,2}, 2 is in set1 -> res = {2} -> [2].

#- Time: O(n + m)  build set1 in O(n), scan nums2 in O(m).
#- Space: O(n + m)  set1 plus the result set.

# 1st Solution Follow ups:
# Q: Why is the result a set?
# A: nums2 can repeat a value, and the answer wants each shared value once.
# Q: Which array goes in the first set?
# A: The smaller one, so memory is the min of the two sizes.
#
# Potential interview follow up- What if the arrays are already sorted, or one is way smaller than the other?
# Yes. Already sorted -> use the two pointer version directly, O(n + m) time and O(1) extra space, no sort cost.
# One much smaller -> put the SMALLER one in the set and stream the bigger one against it, so memory is O(min(n, m)).
from typing import List
class Solution:
    def intersectionSmallerFirst(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n + m), Space: O(min(n, m))
        if len(nums1) > len(nums2):  #make nums1 the smaller one
            nums1, nums2 = nums2, nums1
        small = set(nums1)  #only the small array is held as a set
        res = set()
        for num in nums2:  #the big array is just streamed through, never stored
            if num in small:
                res.add(num)
        return list(res)

#2nd Solution- Sort + Two Pointers
#PSEUDOCODE
# FUNCTION intersection(nums1, nums2):
#     sort both arrays
#     i = 0, j = 0, res = []
#     WHILE i < len(nums1) AND j < len(nums2):
#         IF nums1[i] < nums2[j]: i += 1          # nums1 is behind, catch it up
#         ELSE IF nums1[i] > nums2[j]: j += 1     # nums2 is behind, catch it up
#         ELSE:                                   # match
#             IF res is empty OR res[-1] != nums1[i]: append nums1[i]   # skip duplicates
#             i += 1, j += 1
#     RETURN res
from typing import List
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n log n + m log m), Space: O(1) extra besides the output (sorting in place)
        nums1.sort()  #sorted order lets us walk both arrays in lockstep
        nums2.sort()
        i = j = 0  #i walks nums1, j walks nums2
        res = []
        while i < len(nums1) and j < len(nums2):  #stop as soon as either array runs out
            if nums1[i] < nums2[j]:
                i += 1  #nums1's value is smaller than everything left in nums2, it can't match, move it forward
            elif nums1[i] > nums2[j]:
                j += 1  #same logic for nums2's value
            else:  #equal values, we found a shared value
                if not res or res[-1] != nums1[i]:  #sorted means duplicates sit side by side, so only compare with the last value we added to avoid repeats
                    res.append(nums1[i])
                i += 1  #move both pointers past this match
                j += 1
        return res

# 2nd Solution Logic:
# Sort both arrays, then put a pointer i on nums1 and a pointer j on nums2, both at 0.
# Compare nums1[i] and nums2[j]. The smaller one can't match anything left in the other array, so move that pointer forward.
# If they're equal, we found a shared value. Add it unless it's the same as the last value in the result (sorted order puts duplicates side by side).
# After a match, move both pointers forward.
# Stop when either pointer runs out of its array.
#- Time: O(n log n + m log m)  the sorts (the walk itself is O(n + m)).
#- Space: O(1)  besides the output, but it reorders the caller's arrays.

# 2nd Solution Follow ups:
# Q: Why is checking the last result enough to dedupe?
# A: Sorted order puts duplicates right next to each other.

#3rd Solution- One Liner
from typing import List
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n + m), Space: O(n + m)
        return list(set(nums1) & set(nums2))  #& between two sets is their intersection, already deduped


# ======================================================================================================
#12. Intersection of Two Arrays II (LC 350)
# ======================================================================================================

#1. Restate the problem
#"So we're given two arrays, and we need to return their intersection where each value shows up as many times as it
# appears in BOTH arrays, so duplicates count this time."

#2. Clarifying questions
#Are the arrays sorted? (Then two pointers beats the map on space.)
#Is one array much smaller than the other, or too big to fit in memory? (I'd count the smaller one.)
#Does the output need to come back in a particular order, like sorted?

#3. Strategy/method, trade offs
#Pattern: This is a multiset-intersection problem: return shared values while preserving the smaller occurrence count from the two arrays.
#- Alternatives: Sorting both arrays and using two pointers takes O(n log n + m log m) time and O(1) extra space if sorting in place. It is a good choice when the arrays are already sorted or memory is tight.
#- I'm going with: Count nums1 in a hash map. Then walk nums2; whenever a number has a count above 0, add it to the result and subtract 1 from its count.
#- Why it fits: Each match uses up one available copy from nums1, so the result naturally contains each value the minimum number of times it appears in the two arrays.
#- Trade off: O(n + m) time and O(n) space. The count map uses extra memory, but avoids sorting and handles duplicates directly.

#4. Edge cases
#Value appears 3 times in one array and 2 in the other -> appears 2 times in the result.
#No overlap -> empty list.
#One array empty -> empty list.

#PSEUDOCODE
# FUNCTION intersect(nums1, nums2):
#     counts = map of num -> how many times it appears in nums1        # our "inventory"
#     res = []
#     FOR each num in nums2:
#         IF counts[num] > 0:             # nums1 still has an unused copy
#             append num to res
#             counts[num] -= 1            # spend it so we never over count
#     RETURN res

#1st solution- Hash Map Count
from typing import List
class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n + m), Space: O(n)
        counts = {}  #num -> how many unused copies of it nums1 can still "give"
        for num in nums1:
            counts[num] = counts.get(num, 0) + 1

        res = []
        for num in nums2:
            if counts.get(num, 0) > 0:  #nums1 has this value AND we haven't used up all its copies yet
                res.append(num)
                counts[num] -= 1  #spend one copy so a value can't appear more times than nums1 has it
        return res

# 1st Solution Logic:
# Count every number in nums1. This is the inventory of copies nums1 can still give.
# Go through nums2. If a number still has a count above 0 in the inventory, add it to the result.
# Then subtract 1 from its count. That copy is spent, so a value never appears more times than nums1 has it.
# So each value lands in the result min(count in nums1, count in nums2) times.
# Tracing [1,2,2,1] and [2,2]: counts {1:2, 2:2}. First 2 -> take it (1 left), second 2 -> take it (0 left) -> [2,2].

#- Time: O(n + m)  one pass over each array.
#- Space: O(n)  the count map of nums1 (swap the arrays if nums1 is the bigger one).

# 1st Solution Follow ups:
# Q: Why decrement instead of just checking membership?
# A: Each copy in nums1 can only be used once, so the result is capped at the smaller of the two counts.
#
# Potential interview follow up- What if the arrays are sorted? What if nums1 is much smaller than nums2? What if nums2 lives on disk and doesn't fit in memory?
# Yes. Sorted -> skip the sort and run the two pointer walk, O(n + m) time with O(1) space.
# nums1 much smaller -> build the count map from nums1 (the small one) and stream through nums2, so memory is O(n) for the small array only.
# nums2 on disk, nums1 fits in memory -> same thing, count nums1 and read nums2 in chunks, never loading all of it. Code for that:
from collections import Counter
from typing import List
class Solution:
    def intersectStream(self, nums1: List[int], nums2_chunks) -> List[int]:
        # nums2_chunks is any iterable that yields chunks (lists) of nums2, e.g. reading a file block by block
        # Time: O(n + m), Space: O(n + chunk size)
        counts = Counter(nums1)  #only the small array lives fully in memory
        res = []
        for chunk in nums2_chunks:  #pull one chunk of nums2 at a time, never the whole thing
            for num in chunk:
                if counts[num] > 0:  #Counter returns 0 for missing keys, so this is safe for values not in nums1
                    res.append(num)
                    counts[num] -= 1  #spend a copy, same inventory idea as the 1st solution
        return res
# Neither fits in memory -> external merge sort both files then do the two pointer merge, or hash partition both files into B bucket files by hash(value) % B
# so equal values always land in the same bucket pair, then intersect each bucket pair in memory one at a time.

#2nd Solution- Sort + Two Pointers
from typing import List
class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # Time: O(n log n + m log m), Space: O(1) extra besides the output
        nums1.sort()  #sorting lets us compare front values and discard the smaller one safely
        nums2.sort()
        i = j = 0  #i walks nums1, j walks nums2
        res = []
        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                i += 1  #nums1's value is too small to match anything left in nums2
            elif nums1[i] > nums2[j]:
                j += 1  #nums2's value is too small to match anything left in nums1
            else:
                res.append(nums1[i])  #match. No dedupe check this time since duplicates SHOULD be kept
                i += 1  #advance both so this pair of copies can't be matched again
                j += 1
        return res

# 2nd Solution Logic:
# Sort both arrays, with pointers i and j at 0.
# The smaller front value can't match anything left on the other side, so move that pointer forward.
# On equal values, add the value to the result and move BOTH pointers, so this pair of copies can't be matched again.
# No duplicate check this time, repeated values should stay.
# Stop when either array runs out.
#- Time: O(n log n + m log m)  sorts dominate, the walk is O(n + m).
#- Space: O(1)  besides the output.

# 2nd Solution Follow ups:
# Q: Why no dedupe check this time?
# A: Duplicates should be kept, since each match is a real pairing of two copies.


# ======================================================================================================
#13. Isomorphic Strings (LC 205)
# ======================================================================================================

#1. Restate the problem
#"So we're given two strings, and we need to return True if we can replace characters in s to get t, where every
# character maps to exactly one character and no two different characters map to the same one."

#2. Clarifying questions
#Is it case sensitive, and is the character set ASCII or full unicode? (Decides a 256 slot array vs a dict.)
#Do I only return True/False, or do they also want the actual mapping back?
#Could the strings be long enough that building two maps matters? (It's still O(1) space for a fixed alphabet.)

#3. Strategy/method, trade offs
#Pattern: This is a one-to-one character-mapping problem: each character in s must always map to the same character in t, and no two characters can map to the same character.
#- Alternatives: One hash map checks only s -> t, but misses conflicts in the reverse direction. Comparing the number of distinct characters is also not enough to verify the exact mapping.
#- I'm going with: Use two hash maps, s -> t and t -> s. Walk both strings together and check that any existing mapping agrees with the current pair; then store both directions.
#- Why it fits: Checking both directions guarantees the mapping is consistent and one-to-one.
#- Trade off: O(n) time and O(1) space for a fixed alphabet, or O(k) space for k distinct characters. Two maps use extra memory, but prevent invalid many-to-one mappings.

#4. Edge cases
#Different lengths -> False.
#"ab" vs "aa" -> a->a ok, b->a conflicts with t -> s map (a already came from 'a') -> False.
#Same string -> True.
#Empty strings -> True.

#PSEUDOCODE
# FUNCTION isIsomorphic(s, t):
#     IF len(s) != len(t): RETURN False
#     s_to_t = {}, t_to_s = {}
#     FOR each pair (c1, c2) at the same index:
#         IF c1 already maps to something != c2: RETURN False     # c1 can't map to two things
#         IF c2 already came from something != c1: RETURN False   # two chars can't map to the same one
#         s_to_t[c1] = c2, t_to_s[c2] = c1
#     RETURN True

#1st solution- Two Hash Maps
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Time: O(n), Space: O(1) for a fixed alphabet
        if len(s) != len(t):  #mismatched lengths can never be a one to one replacement
            return False
        s_to_t = {}  #each s char -> the t char it has been replaced with
        t_to_s = {}  #each t char -> the s char that produced it, this enforces "no two chars map to the same one"

        for c1, c2 in zip(s, t):  #zip walks both strings together, c1 from s and c2 from t at the same index
            if c1 in s_to_t and s_to_t[c1] != c2:  #c1 was already mapped to a DIFFERENT char earlier, one char can't map to two
                return False
            if c2 in t_to_s and t_to_s[c2] != c1:  #c2 was already claimed by a DIFFERENT s char, two chars can't map to one
                return False
            s_to_t[c1] = c2  #record the pairing in both directions (harmless to rewrite an existing matching one)
            t_to_s[c2] = c1
        return True

# 1st Solution Logic:
# If the lengths differ, return False.
# Keep two maps: s_to_t (what each s letter turned into) and t_to_s (which s letter produced each t letter).
# Walk both strings together, c1 from s and c2 from t.
# If c1 already maps to a different letter than c2, one letter would need two replacements, return False.
# If c2 was already produced by a different letter than c1, two letters would become the same one, return False.
# Otherwise record the pairing in both maps and keep going. If the loop ends, return True.
# Tracing "egg" vs "add": e->a, g->d, then g->d again matches -> True. "foo" vs "bar": o->a then o->r conflicts -> False.

#- Time: O(n)  single pass over the strings.
#- Space: O(1)  each map has at most as many keys as the alphabet size (O(k) for unicode).

# 1st Solution Follow ups:
# Q: Why two maps, isn't one enough?
# A: One map doesn't stop two different letters mapping to the same one, so "ab" and "aa" would wrongly pass.
#
# Potential interview follow up- Word Pattern (LC 290): same idea but pattern letters map to whole WORDS?
# Yes. Split the sentence into words and run the exact same two map check between the pattern letters and the words.
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        # Time: O(n), Space: O(n)
        words = s.split()  #split on whitespace to get the list of words
        if len(pattern) != len(words):  #one pattern letter per word, so counts must match
            return False
        char_to_word, word_to_char = {}, {}  #same two direction maps, now between letters and words
        for c, w in zip(pattern, words):
            if c in char_to_word and char_to_word[c] != w:  #this letter already stands for a different word
                return False
            if w in word_to_char and word_to_char[w] != c:  #this word is already claimed by a different letter
                return False
            char_to_word[c] = w
            word_to_char[w] = c
        return True

#2nd Solution- One Map + a Set of Used Characters
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Time: O(n), Space: O(1) for a fixed alphabet
        if len(s) != len(t):
            return False
        mapping = {}  #s char -> t char
        used = set()  #t chars that some s char has already claimed (replaces the reverse map)
        for c1, c2 in zip(s, t):
            if c1 in mapping:  #we've decided what c1 turns into before
                if mapping[c1] != c2:  #and it's not c2, so c1 would need two different replacements
                    return False
            else:  #c1 is brand new, so we're about to assign it a partner
                if c2 in used:  #but c2 already belongs to some other s char
                    return False
                mapping[c1] = c2  #lock in the new pairing
                used.add(c2)  #and mark c2 as taken
        return True

# 2nd Solution Logic:
# Keep one map (s letter -> t letter) and a set of t letters that are already used.
# Walk both strings together. If c1 already has a mapping, it has to equal c2, otherwise return False.
# If c1 is new, check that c2 isn't already used by another letter. If it is, return False.
# Otherwise save the mapping and add c2 to used.
# The set replaces the reverse map, since all we ever ask about t letters is "already taken?".
#- Time: O(n)  single pass.
#- Space: O(1)  fixed alphabet.

# 2nd Solution Follow ups:
# Q: Why only check the used set when c1 is new?
# A: If c1 is already mapped to c2, then c2 being used by c1 itself is fine.

#3rd Solution- Normalize Both Strings to a Pattern
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        # Time: O(n), Space: O(n) for the two pattern lists
        def pattern(x):  #turns a string into the "shape" of its repeats
            first = {}  #char -> id, handed out in order of first appearance (0, 1, 2 ...)
            return [first.setdefault(c, len(first)) for c in x]  #setdefault inserts c with the next id only if it's new, and returns its id. "egg" -> [0,1,1], "add" -> [0,1,1]
        return len(s) == len(t) and pattern(s) == pattern(t)  #same length and identical shape means isomorphic

# 3rd Solution Logic:
# Write a helper that turns a string into its shape: give each character an id in order of first appearance (0, 1, 2 ...).
# "egg" becomes [0, 1, 1] and "add" also becomes [0, 1, 1].
# If the lengths match and the two shapes are identical, the strings are isomorphic.


# ======================================================================================================
#14. Single Number (LC 136)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array where every number appears twice except one, and we need to return that one number that appears only once."

#2. Clarifying questions
#Do I need to stay at O(1) extra space, or is a set fine? (That decides set vs XOR.)
#Can I modify the input array? (Sorting would be another option.)
#Are the values bounded to a fixed bit width like 32 bit ints? (That matters for the bit manipulation follow ups.)

#3. Strategy/method, trade offs
#Pattern: This is a pair-cancellation problem: every value appears twice except one, so paired values can be removed as they are encountered.
#- Alternatives: Brute force counting each number takes O(n^2) time and O(1) space. XOR takes O(n) time and O(1) space because a ^ a = 0 and a ^ 0 = a.
#- I'm going with: Use a hash set toggle. If a number isn't in the set, add it. If it is already there, remove it because its pair has appeared. Return the one value left.
#- Why it fits: Every number that appears twice is added and then removed, leaving only the unpaired number.
#- Trade off: O(n) time and O(n) space. The set is easy to understand, while XOR is the better choice if the follow-up requires constant extra space.

#4. Edge cases
#Single element array -> that's the answer.
#Negative numbers -> fine for a set (and for XOR).
#Single number is at the very start or very end -> order doesn't matter.

#1st solution- Hash Set Toggle
from typing import List
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n)
        seen = set()  #numbers we've seen an ODD number of times so far (so currently unpaired)
        for num in nums:
            if num in seen:
                seen.remove(num)  #second time we see it, its pair is found, so cancel it out of the set
            else:
                seen.add(num)  #first time we see it, hold onto it until its pair shows up
        return seen.pop()  #everything paired up and vanished except the single number, pop() returns that last element

# 1st Solution Logic:
# Make an empty set seen. It holds the numbers that are currently unpaired.
# For each number: if it's in seen, its pair just showed up, so remove it.
# If it's not in seen, add it and wait for its pair.
# Every number that appears twice gets added then removed, so it disappears from the set.
# At the end only the single number is left, pop it and return it.
# Tracing [4,1,2,1,2]: add 4, add 1, add 2, remove 1, remove 2 -> {4} -> return 4.

#- Time: O(n)  single pass, O(1) per add/remove.
#- Space: O(n)  worst case about half the array sits in the set before pairs cancel.

# 1st Solution Follow ups:
# Q: Why toggle instead of counting?
# A: Only unpaired values stay in the set, so the answer is just whatever is left.
#
# Potential interview follow up- Single Number II (LC 137): every number appears THREE times except one?
# Yes. XOR no longer cancels triples, so I count each bit position across all numbers. Any bit whose total isn't divisible by 3
# belongs to the single number. O(32 * n) = O(n) time, O(1) space. (A Counter would be the O(n) space hash map version.)
from typing import List
class Solution:
    def singleNumberII(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        res = 0  #we rebuild the single number one bit at a time
        for bit in range(32):  #check each of the 32 bit positions
            total = sum((num >> bit) & 1 for num in nums)  #(num >> bit) & 1 reads that bit of num (0 or 1), the sum is how many numbers have it set
            if total % 3:  #numbers that appear 3 times add a multiple of 3 to this count, so a leftover means the single number has this bit
                res |= (1 << bit)  #turn that bit on in the result
        if res >= 2 ** 31:  #Python ints are unbounded, so if the 32nd (sign) bit was set the real answer is negative
            res -= 2 ** 32  #convert from unsigned back to a negative 32 bit value
        return res

#2nd Solution- XOR (the O(1) space one)
from typing import List
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        res = 0  #0 is the "do nothing" value for XOR, since 0 ^ a = a
        for num in nums:
            res ^= num  #^ is XOR. a ^ a = 0, so any number seen twice wipes itself out, and order doesn't matter
        return res  #only the unpaired number survives

# 2nd Solution Logic:
# Start res at 0. XOR with 0 changes nothing (0 ^ a = a).
# XOR every number into res.
# A number XORed with itself gives 0 (a ^ a = 0), and order doesn't matter, so every pair wipes itself out.
# Only the number with no pair survives. Return res.
# Tracing [4,1,2,1,2]: 0^4=4, 4^1=5, 5^2=7, 7^1=6, 6^2=4 -> return 4.
#- Time: O(n)  single pass.
#- Space: O(1)  one variable.

# 2nd Solution Follow ups:
# Q: Why start the result at zero?
# A: Zero is the XOR identity, and order doesn't matter because XOR is commutative.
# Q: What if two numbers appear once?
# A: XOR everything to get a xor b, split the numbers by any set bit in it, and XOR each group.

#3rd Solution- Math with a Set
from typing import List
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n)
        return 2 * sum(set(nums)) - sum(nums)  #set sum counts each value once, doubling it counts pairs twice and the single number twice, subtracting the real sum (single counted once) leaves exactly the single number

# 3rd Solution Logic:
# Take the sum of the set (each distinct value once) and double it.
# Subtract the real sum of the array (each pair counted twice, the single number counted once).
# Pairs cancel out, and the single number is counted twice minus once, so what's left is exactly the single number.
# 2 * (a + b + c) - (a + a + b + b + c) = c. Cute, but it uses O(n) space.


# ======================================================================================================
#15. Invalid Transactions (LC 1169)
# ======================================================================================================

#1. Restate the problem
#"So we're given a list of transaction strings formatted as 'name,time,amount,city', and we need to return the ones that
# are possibly invalid, meaning the amount is over 1000, or there's another transaction with the same name in a
# DIFFERENT city within 60 minutes (inclusive)."

#2. Clarifying questions
#Does the output need to follow the original input order, or is any order fine?
#Can the input be large, like one person with 10^5 transactions? (That decides if O(n^2) same-name scanning is acceptable.)
#Are the transactions already sorted by time, or could they come in any order, and can two have the exact same timestamp?

#3. Strategy/method, trade offs
#Pattern: This is a grouped-comparison problem: a transaction is invalid based on its own amount or another transaction with the same name in a different city within 60 minutes.
#- Alternatives: Brute force compares every transaction with every other transaction in O(n^2) time and O(1) extra space. Grouping by name still has O(n^2) worst-case time if all transactions share one name, but avoids comparing different names.
#- I'm going with: Parse the transactions and group them by name in a hash map. Then for each transaction, mark it invalid if amount > 1000; otherwise scan only transactions with the same name and check for a different city within 60 minutes.
#- Why it fits: Transactions with different names can never invalidate one another, so grouping narrows the comparisons to relevant candidates.
#- Trade off: O(n^2) worst-case time and O(n) space for the groups. Grouping adds storage, but avoids unnecessary comparisons across different names.

#4. Edge cases
#Amount exactly 1000 -> valid, only > 1000 is invalid.
#Exactly 60 minutes apart -> counts as invalid (inclusive).
#Same name, same city, close in time -> NOT invalid, the city has to differ.
#Different name, different city, close in time -> NOT invalid.
#Identical duplicate strings -> iterate the original list so both copies are checked and returned.

#PSEUDOCODE
# FUNCTION invalidTransactions(transactions):
#     parse each string into (name, time, amount, city), group the parsed tuples by name in a hash map
#     FOR each transaction in original order:
#         IF amount > 1000: add to result, move on
#         FOR each other transaction with the SAME name:
#             IF city is different AND abs(time difference) <= 60: add to result, stop checking this one
#     RETURN result

#1st solution- Group by Name
from collections import defaultdict
from typing import List
class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        # Time: O(n^2) worst case, Space: O(n)
        by_name = defaultdict(list)  #name -> every parsed transaction by that person (defaultdict auto-creates the list)
        parsed = []  #parsed version of each transaction, same order as the input list
        for t in transactions:
            name, time, amount, city = t.split(",")  #"alice,20,800,mtv" -> four string fields
            rec = (name, int(time), int(amount), city)  #time and amount come in as strings, convert so we can do math and comparisons
            parsed.append(rec)
            by_name[name].append(rec)  #file it under the person's name so we only compare same-name transactions later

        res = []
        for t, (name, time, amount, city) in zip(transactions, parsed):  #zip pairs each ORIGINAL string (what we return) with its parsed fields (what we check)
            if amount > 1000:  #rule 1: amount too large (exactly 1000 is fine)
                res.append(t)
                continue  #already invalid, skip the rule 2 scan
            for _, time2, _, city2 in by_name[name]:  #rule 2: compare against everything this same person did. _ ignores fields we don't need
                if city2 != city and abs(time - time2) <= 60:  #different city AND within 60 minutes either direction (<= makes it inclusive)
                    res.append(t)
                    break  #one conflicting transaction is enough, stop scanning
        return res  #built from the original list in order, so duplicates and ordering are preserved

# 1st Solution Logic:
# Parse every transaction into (name, time, amount, city), and group the parsed transactions by name.
# Parse everything first. A later transaction can make an earlier one invalid, so each one needs to see all the others by that name.
# Go through the ORIGINAL list in order. If the amount is over 1000, it's invalid, add it and skip the city check.
# Otherwise scan only this person's transactions. If one is in a different city and within 60 minutes (either direction, inclusive), it's invalid.
# One conflict is enough, add it and stop scanning. A transaction never conflicts with itself, its city equals its own city.
# Walking the original list keeps the output order and the duplicates.
# Tracing ["alice,20,800,mtv","alice,50,100,beijing"]: same name, different city, |20 - 50| = 30 <= 60 -> both are invalid.

#- Time: O(n^2)  worst case all transactions share a name so each one scans the whole group.
#- Space: O(n)  parsed list plus the name map.

# 1st Solution Follow ups:
# Q: Why parse everything before checking?
# A: The rule is symmetric, so a later transaction can make an earlier one invalid.
# Q: Why zip the original strings with the parsed ones?
# A: I check the parsed numbers but have to return the original strings, duplicates included.
#
# Potential interview follow up- What if transactions stream in live and I need to flag them as they arrive?
# Yes. Keep, per name, a deque of recent transactions. When a new one arrives, drop entries older than 60 minutes from the front,
# check the remaining for a different city (and flag BOTH the new one and the matching old ones since the rule is symmetric), then append the new one.
# The deque stays small because only the last 60 minutes are kept, so each arrival is amortized O(window size).
from collections import defaultdict, deque
from typing import List
class TransactionMonitor:
    # process: amortized O(window size) per arrival, Space: O(transactions in the last 60 minutes)
    # Assumes transactions arrive in non-decreasing time order.
    def __init__(self):
        self.recent = defaultdict(deque)  #name -> deque of [time, city, raw string, already_flagged]

    def process(self, raw: str) -> List[str]:
        name, time, amount, city = raw.split(",")
        time, amount = int(time), int(amount)
        window = self.recent[name]
        while window and window[0][0] < time - 60:  #front of the deque is the oldest, anything older than 60 minutes can never conflict again
            window.popleft()

        newly_flagged = []  #transactions that became invalid because of this arrival
        flag_new = amount > 1000  #rule 1 for the new transaction
        for entry in window:
            if entry[1] != city:  #different city inside the 60 minute window -> conflict, and it's symmetric
                flag_new = True
                if not entry[3]:  #flag the old one only once
                    entry[3] = True
                    newly_flagged.append(entry[2])
        if flag_new:
            newly_flagged.append(raw)
        window.append([time, city, raw, flag_new])  #remember it for future arrivals
        return newly_flagged

#2nd Solution- Sort by Time + Sliding Window (the optimized one)
#PSEUDOCODE
# FUNCTION invalidTransactions(transactions):
#     bad = set of indices that are invalid
#     group (time, city, index) by name; mark any amount > 1000 as bad right away
#     FOR each name's group, sorted by time:
#         window = counts of cities for transactions whose time is within [t - 60, t + 60]  # lo and hi pointers only move forward
#         FOR each transaction (t, city) in the group:
#             move hi forward to include everything with time <= t + 60, add their cities to window
#             move lo forward to drop everything with time < t - 60, remove their cities from window
#             IF (window size - window count of THIS city) > 0: mark bad     # someone in the window has a different city
#     RETURN transactions whose index is in bad, in the original order
from collections import defaultdict, Counter
from typing import List
class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        # Time: O(n log n), Space: O(n)
        by_name = defaultdict(list)  #name -> list of (time, city, original index)
        bad = set()  #original indices of invalid transactions (a set so we never double add one)
        for idx, t in enumerate(transactions):
            name, time, amount, city = t.split(",")
            time, amount = int(time), int(amount)  #convert both from strings in one line
            if amount > 1000:
                bad.add(idx)  #rule 1, flagged immediately
            by_name[name].append((time, city, idx))  #we keep idx so we can map back to the original string at the end

        for group in by_name.values():  #handle each person independently
            group.sort()  #sorting tuples sorts by time first, so the 60 minute range becomes one contiguous stretch
            cnt = Counter()  #city -> how many transactions in the current window have that city
            lo = hi = 0  #window is group[lo:hi], both pointers only ever move forward
            for time, city, idx in group:
                while hi < len(group) and group[hi][0] <= time + 60:  #grow the window right to include everything up to 60 minutes AFTER this one
                    cnt[group[hi][1]] += 1  #group[hi][1] is that transaction's city
                    hi += 1
                while group[lo][0] < time - 60:  #shrink the window left, drop everything more than 60 minutes BEFORE this one
                    cnt[group[lo][1]] -= 1
                    lo += 1
                if hi - lo - cnt[city] > 0:  #hi - lo = total transactions in window, minus the ones in OUR city. Anything left is a different city within 60 minutes
                    bad.add(idx)
        return [t for i, t in enumerate(transactions) if i in bad]  #rebuild in original input order using the saved indices

# 2nd Solution Logic:
# Parse each transaction and mark amounts over 1000 as bad right away. Group (time, city, original index) by name.
# For each person, sort their transactions by time, so "within 60 minutes" is one contiguous slice.
# Keep a window [lo, hi) and a count of the cities inside it. For each transaction, grow hi to include everything up to 60 minutes after it, and move lo past everything more than 60 minutes before it.
# The window includes the transaction itself, so (window size - count of its own city) is how many are in a DIFFERENT city.
# If that's above 0, mark it bad. lo and hi only move forward, so each person's walk is linear.
# At the end, return the bad transactions in their original input order.
#- Time: O(n log n)  sorting each group dominates, the window pointers only move forward so the walk is O(n).
#- Space: O(n)  the groups and the bad set.

# 2nd Solution Follow ups:
# Q: Why does window size minus same-city count work?
# A: It leaves the number of window entries in a different city, and anything above zero is a conflict.
# Q: Why isn't it quadratic?
# A: The two pointers only move forward, so each moves at most the group length.


# ======================================================================================================
#16. LRU Cache (LC 146)
# ======================================================================================================

#1. Restate the problem
#"So we're asked to design a cache with a fixed capacity, where get(key) and put(key, value) both run in O(1), and when
# we go over capacity we kick out the LEAST recently used key."

#2. Clarifying questions
#Can I use Python's built in OrderedDict, or do you want me to build the linked list by hand?
#Does this need to be thread safe, with multiple threads calling get and put at once?
#Do entries ever need to expire by time (TTL), or only by capacity?

#3. Strategy/method, trade offs
#Pattern: This is a recency-ordering problem: support O(1) key lookup while also tracking which key was used least recently.
#- Alternatives: Python's OrderedDict provides the same behavior with move_to_end() and popitem(last=False), making it shorter to implement. A plain hash map alone cannot efficiently identify and remove the least-recently-used key.
#- I'm going with: Combine a hash map and a doubly linked list. The map points each key to its node. The list keeps least-recently-used at the left and most-recently-used at the right, so a node can be moved or removed in O(1). Use dummy left and right nodes to avoid null edge cases.
#- Why it fits: The map finds a node directly, and the doubly linked list supports removing it from the middle and moving it to the most-recent end in constant time.
#- Trade off: O(1) time for get and put, and O(capacity) space. The manual structure is more code, but demonstrates how both operations stay constant time.

#4. Edge cases
#Capacity 1 -> every new put evicts the previous key.
#put on an existing key -> update the value AND move it to most recent, no eviction needed.
#get on a missing key -> -1, don't touch the list.
#get on an existing key -> refreshes it, so it becomes the most recent.

#PSEUDOCODE
# INIT: cache = {} (key -> node), dummy left and dummy right nodes linked to each other
# remove(node): connect node.prev and node.next to each other, skipping node
# insert(node): put node just before the right dummy (most recent spot)
# get(key): IF key in cache: remove then insert that node (refresh it), return value ELSE return -1
# put(key, value): IF key in cache remove its old node
#                  create a new node, store in cache, insert it
#                  IF size > capacity: lru = left.next, remove it, delete its key from the cache

#1st solution- Hash Map + Doubly Linked List
class Node:
    def __init__(self, key=0, val=0):
        self.key = key  #we store the key in the node so when we evict the node we know which cache entry to delete
        self.val = val
        self.prev = None  #pointer to the node on the left (less recently used side)
        self.next = None  #pointer to the node on the right (more recently used side)

class LRUCache:
    # Time: O(1) for get and put, Space: O(capacity)
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}  #key -> node, gives O(1) access to any node
        self.left = Node()  #dummy sentinel, left.next is always the LEAST recently used real node
        self.right = Node()  #dummy sentinel, right.prev is always the MOST recently used real node
        self.left.next = self.right  #empty list to start: the two dummies point at each other
        self.right.prev = self.left  #dummies mean we never have to special case an empty list or the ends

    def remove(self, node):  #unlink a node from wherever it sits in the list
        prev, nxt = node.prev, node.next  #save both neighbors before rewiring
        prev.next = nxt  #left neighbor now skips over node
        nxt.prev = prev  #right neighbor now skips back over node

    def insert(self, node):  #put a node at the most recent end (right before the right dummy)
        prev = self.right.prev  #the node currently holding the most recent spot
        prev.next = node  #splice node in after it...
        node.prev = prev
        node.next = self.right  #...and before the right dummy
        self.right.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])  #pull the node out of its current position
            self.insert(self.cache[key])  #put it back at the most recent end because we just used it
            return self.cache[key].val
        return -1  #key not in the cache

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])  #existing key: unlink the old node, we'll replace it with a fresh one holding the new value
        self.cache[key] = Node(key, value)  #create the new node and register it in the map
        self.insert(self.cache[key])  #newest item goes to the most recent end

        if len(self.cache) > self.cap:  #we're over capacity, so evict
            lru = self.left.next  #the real node right after the left dummy is the least recently used
            self.remove(lru)  #unlink it from the list
            del self.cache[lru.key]  #and delete it from the map, this is why the node stores its key

# 1st Solution Logic:
# Use two structures: a map key -> node for instant lookup, and a doubly linked list ordered by recency.
# Two dummy nodes sit at the ends. left.next is the LEAST recently used, right.prev is the MOST recently used.
# get: if the key is there, unlink its node and re-insert it at the right end (we just used it), then return its value. Otherwise return -1.
# put: if the key exists, unlink the old node. Make a new node, add it to the map and insert it at the right end.
# If the cache is now over capacity, the node right after the left dummy is the oldest. Unlink it and delete its key from the map (that's why the node stores its key).
# Tracing capacity 2: put(1,1), put(2,2), get(1) -> order is 2,1. put(3,3) evicts 2 (left.next) -> order is 1,3. get(2) -> -1.

#- Time: O(1)  dict lookups plus pointer rewiring, no loops anywhere.
#- Space: O(capacity)  at most capacity nodes plus the 2 dummies.

# 1st Solution Follow ups:
# Q: Why a doubly linked list?
# A: Removing a middle node needs its predecessor, and a singly linked list would need a linear scan.
# Q: Why store the key in the node?
# A: On eviction I need to know which map entry to delete.
#
# Potential interview follow up- How would you make it thread safe?
# Yes. get and put both mutate the order, so even reads are writes. Simplest is a single lock around each method (coarse grained),
# which is correct but serializes everything. For more throughput you'd shard the cache into several smaller LRUs by hash(key) % shards,
# each with its own lock, so threads touching different shards don't block each other.

import threading
from collections import OrderedDict
class ThreadSafeLRUCache:
    # Time: O(1) per op (plus lock wait), Space: O(capacity)
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = OrderedDict()
        self.lock = threading.Lock()  #a mutex: only one thread can be inside a `with self.lock` block at a time

    def get(self, key: int) -> int:
        with self.lock:  #acquires the lock here and always releases it when the block ends, even on an error
            if key not in self.cache:
                return -1
            self.cache.move_to_end(key)  #a read still reorders the cache, which is why reads need the lock too
            return self.cache[key]

    def put(self, key: int, value: int) -> None:
        with self.lock:  #whole check-then-modify sequence runs as one uninterrupted step
            self.cache[key] = value
            self.cache.move_to_end(key)
            if len(self.cache) > self.cap:
                self.cache.popitem(last=False)
# Related follow up: LFU Cache (LC 460) evicts the LEAST FREQUENTLY used instead. Same idea but the second structure groups keys by
# frequency (freq -> ordered keys) and tracks the current minimum frequency, still O(1) per operation.

#2nd Solution- OrderedDict (the shortcut)
from collections import OrderedDict
class LRUCache:
    # Time: O(1) for get and put, Space: O(capacity)
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = OrderedDict()  #a dict that remembers insertion order AND can move keys around in O(1)

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  #moves the key to the right end = most recently used
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        self.cache[key] = value  #insert new or overwrite existing
        self.cache.move_to_end(key)  #either way it was just used, so it becomes the most recent
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)  #last=False pops from the LEFT end, which is the least recently used

# 2nd Solution Logic:
# OrderedDict keeps keys in order: left end is the least recently used, right end is the most recently used.
# get: if the key is missing, return -1. Otherwise move_to_end (it was just used) and return its value.
# put: write the value, then move_to_end. A new or updated key is the most recent either way.
# If the size is over capacity, popitem(last=False) removes the oldest key from the left end.
# Internally it's the same hash map + doubly linked list as the 1st solution.
#- Time: O(1)  move_to_end and popitem are constant time.
#- Space: O(capacity).

# 2nd Solution Follow ups:
# Q: Would you submit this in an interview?
# A: I'd ask first, since interviewers usually want the manual list and map, and OrderedDict hides the point.


# ======================================================================================================
#17. Design HashMap (LC 706)
# ======================================================================================================

#1. Restate the problem
#"So we're asked to build our own hash map from scratch, without using the built in dict, supporting put, get and remove."

#2. Clarifying questions
#Are the keys always non-negative ints, or could they be strings or other types? (Non-ints need a real hash function.)
#Do I need to resize as it grows, or is a fixed number of buckets fine for the expected size?
#Does it need to be thread safe, or support iterating over the keys in some order?

#3. Strategy/method, trade offs
#Pattern: This is a hash-table implementation problem: map each key to a bucket, then handle collisions when different keys land in the same bucket.
#- Alternatives: A direct-address array of size 10^6 + 1 gives O(1) access with no collisions, but uses a large fixed amount of memory. A single list of all key-value pairs is simpler but requires O(n) lookup.
#- I'm going with: Use an array of buckets with chaining. The hash function key % size selects a bucket, and each bucket stores [key, value] pairs. For a get, put, or remove, scan that bucket for the exact key.
#- Why it fits: The bucket narrows the search, while checking the exact key handles collisions where multiple keys map to the same bucket.
#- Trade off: O(1) average time per operation and O(n) worst-case time if all keys collide; O(n + bucket_count) space. Chaining uses memory proportional to the stored keys instead of allocating a huge direct-address array.

#4. Edge cases
#Two keys in the same bucket (e.g. 1 and 1001 when size is 1000) -> the scan inside the bucket tells them apart.
#put with an existing key -> overwrite, don't append a duplicate.
#get or remove on a missing key -> get returns -1, remove does nothing.

#PSEUDOCODE
# INIT: buckets = array of `size` empty lists
# hash(key) = key % size                      # which bucket the key belongs to
# put(key, value):  bucket = buckets[hash(key)]
#                   IF a pair with this key is in bucket: overwrite its value, RETURN
#                   ELSE append [key, value] to bucket
# get(key):         scan buckets[hash(key)] for the key, RETURN its value, else RETURN -1
# remove(key):      scan buckets[hash(key)] for the key, delete that pair if found

#1st solution- Array of Buckets (Chaining)
class MyHashMap:
    # Time: O(1) average per operation, O(n) worst case, Space: O(n + size)
    def __init__(self):
        self.size = 1000  #number of buckets, our hash function maps every key into 0..999
        self.buckets = [[] for _ in range(self.size)]  #each bucket is its own list of [key, value] pairs (comprehension so they're separate lists, [[]] * n would share one)

    def _bucket(self, key):  #the hash function: modulo squeezes any key into a valid bucket index
        return self.buckets[key % self.size]

    def put(self, key: int, value: int) -> None:
        bucket = self._bucket(key)  #jump straight to the one bucket this key can live in
        for pair in bucket:  #scan the (short) chain for an existing entry with this key
            if pair[0] == key:  #pair[0] is the key, pair[1] is the value
                pair[1] = value  #key exists already, overwrite its value instead of adding a duplicate
                return
        bucket.append([key, value])  #key is new, add it to the chain (a list so we can overwrite pair[1] later)

    def get(self, key: int) -> int:
        for k, v in self._bucket(key):  #only scan the one bucket, not the whole map
            if k == key:
                return v
        return -1  #scanned the whole chain without finding the key

    def remove(self, key: int) -> None:
        bucket = self._bucket(key)
        for i, (k, v) in enumerate(bucket):  #need the index i so we know which entry to delete
            if k == key:
                bucket.pop(i)  #delete that pair from the chain. Safe to modify here because we return immediately
                return

# 1st Solution Logic:
# Make 1000 buckets. Each bucket is a list of [key, value] pairs, and the hash function is key % 1000.
# put: go to the key's bucket and scan it. If the key is there, overwrite its value, otherwise append [key, value].
# get: go to the key's bucket and scan it. Return the value if found, otherwise -1.
# remove: go to the bucket, find the key, and pop that pair.
# Different keys can land in the same bucket (a collision). The scan inside the bucket tells them apart.
# Tracing put(1,1), put(1001,2): both hash to bucket 1, so the bucket holds [[1,1],[1001,2]]. get(1001) scans the bucket and returns 2.

#- Time: O(1) average  bucket lookup is O(1), scanning a short chain is O(n / size). Worst case O(n) if everything collides.
#- Space: O(n + size)  the bucket array plus one pair per stored key.

# 1st Solution Follow ups:
# Q: Why a list comprehension for the buckets?
# A: Multiplying a list of one empty list shares one list, so every key would collide into a single chain.
# Q: Why a prime bucket count?
# A: Patterned keys, like all multiples of 1000, would pile into one bucket when the size is 1000.
#
# Potential interview follow up- What happens when the map gets full of keys and chains get long? Other ways to handle collisions?
# Yes. I resize: once the load factor (count / buckets) passes about 0.75, double the number of buckets and rehash every pair into the new array,
# which keeps chains short. A single resize is O(n) but it happens rarely (doubling), so put stays amortized O(1).
# Another collision strategy is open addressing (linear probing): no chains, on a collision just try the next slot until you find an empty one,
# with tombstones for deletes. It's more cache friendly but degrades faster as the table fills up.
class MyHashMap:
    # Time: O(1) amortized, Space: O(n)
    def __init__(self):
        self.size = 8  #start with a few buckets and grow as needed
        self.count = 0  #how many key/value pairs are stored, needed to compute the load factor
        self.buckets = [[] for _ in range(self.size)]

    def _bucket(self, key):
        return self.buckets[key % self.size]

    def _resize(self):
        old = self.buckets  #keep the old buckets so we can move everything out of them
        self.size *= 2  #double the number of buckets
        self.buckets = [[] for _ in range(self.size)]  #fresh empty table at the new size
        for bucket in old:
            for k, v in bucket:
                self.buckets[k % self.size].append([k, v])  #MUST rehash every key because key % size changes when size changes

    def put(self, key: int, value: int) -> None:
        bucket = self._bucket(key)
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value  #overwrite, count doesn't change
                return
        bucket.append([key, value])
        self.count += 1  #brand new key, so the stored count goes up
        if self.count / self.size > 0.75:  #load factor check: too many pairs per bucket means chains are getting long
            self._resize()

    def get(self, key: int) -> int:
        for k, v in self._bucket(key):
            if k == key:
                return v
        return -1

    def remove(self, key: int) -> None:
        bucket = self._bucket(key)
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                self.count -= 1  #keep the count accurate so the load factor stays correct
                return

#2nd Solution- Direct Address Table (no collisions at all)
class MyHashMap:
    # Time: O(1) guaranteed per operation, Space: O(max key) no matter how few keys are stored
    def __init__(self):
        self.data = [-1] * (10 ** 6 + 1)  #index IS the key, and -1 means "no value stored" (10^6 + 1 slots so key 10^6 fits)

    def put(self, key: int, value: int) -> None:
        self.data[key] = value  #no hashing, no collisions, just write at the key's own slot

    def get(self, key: int) -> int:
        return self.data[key]  #already -1 if the key was never set

    def remove(self, key: int) -> None:
        self.data[key] = -1  #"deleting" just resets the slot to the empty marker

# 2nd Solution Logic:
# Make an array of 10^6 + 1 slots filled with -1. The key IS the index.
# put: write the value at data[key]. get: read data[key], it's -1 if never set. remove: set data[key] back to -1.
# No hashing and no collisions, every operation is one array access.
# The cost is memory: one slot for every possible key, even if only a few are used.
#- Time: O(1)  guaranteed, there are no collisions to scan through.
#- Space: O(max key)  wasteful if you only store a handful of keys.

# 2nd Solution Follow ups:
# Q: Why does it break down in general?
# A: Huge key ranges like 64-bit ints or strings would make the table astronomically big, which is why hashing exists.
# Q: What's the catch with negative one as missing?
# A: It only works because negative one isn't a valid value.


# ============================================================
# CONTENT FROM THE NEWER hashmaps (2).py FILE
# ============================================================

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
