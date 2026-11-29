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
#One pass hash map: store each number with its index. For every num, compute complement = target - num and check if we've
#already seen it. If yes, we found our pair. If not, store the current num and keep going.
#O(n) time, O(n) space. Brute force with two nested loops is O(n^2) time but O(1) space, so it's a fine baseline,
#but the hash map drops the time from quadratic to linear by turning the "search for the partner" step into an O(1) lookup.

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
#Prefix sum + hash map. Keep a running sum as we go. If the running sum is S, then a subarray ending here sums to k
#if some EARLIER prefix equaled S - k. So I store how many times each prefix sum has appeared, and at every index I add
#count[S - k] to the answer. Seed the map with {0: 1} so subarrays starting at index 0 are counted.
#O(n) time, O(n) space. Brute force checks every start/end pair, O(n^2), needs no extra space and is easy to get right,
#but the map turns "find a matching earlier prefix" into an O(1) lookup. Sliding window would be O(1) space but breaks with negatives.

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
#Count characters with a hash map: add 1 for every char in s, subtract 1 for every char in t, then everything must be zero.
#Quick length check first, if the lengths differ it can't be an anagram.
#O(n) time, O(1) space if the alphabet is fixed (26 letters), O(k) for unicode.
#Sorting both strings and comparing is O(n log n) but it's one line and uses no map, so it's a fine baseline,
#the count approach just drops the time to linear.

#4. Edge cases
#Different lengths -> return False right away.
#Same letters, different counts ("aab" vs "abb") -> counts catch it, a plain set comparison would not.
#Both empty -> True.

#1st solution- Hash Map Count
from collections import Counter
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
#Hash map where the KEY represents the anagram family and the VALUE is the list of words in it.
#Build the key from a count of each letter (tuple of 26 counts), so anagrams all produce the same key.
#O(n * k) time where k is the longest word. Using sorted(word) as the key is simpler to write but costs O(k log k) per word,
#so O(n * k log k) overall. Count tuple is slightly faster, sorted key is the easiest to get right.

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
from typing import List
from collections import defaultdict
from collections import Counter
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
from typing import List
from collections import defaultdict
from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Time: O(n * k) hashing + sorting only DISTINCT chars, Space: O(n * k)
        groups = defaultdict(list)
        for word in strs:
            key = tuple(sorted(Counter(word).items()))  #Counter -> (char, count) pairs, sorted so the order is canonical. Works for any character
            groups[key].append(word)
        return list(groups.values())

#2nd Solution- Sorted Word as Key
from typing import List
from collections import defaultdict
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
#Hash map of counts. Go through the array, increment the count for each num, and the moment a count exceeds n // 2, return it.
#O(n) time, O(n) space. Sorting and taking the middle element is O(n log n) and needs no map, easy baseline since the
#majority always lands in the middle. Boyer-Moore voting gets O(n) time AND O(1) space, that's my answer if they ask for the follow up.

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
from typing import List
from typing import Optional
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
#Hash map of value -> its most recent index. For each num, if we've seen it before and the gap to the last index is <= k, return True.
#Always overwrite with the current index, since the latest index is the closest one to any future duplicate.
#O(n) time, O(n) space. A sliding window set of size k also works and keeps space at O(k), brute force checking the next k
#elements for each index is O(n * k) and fine for small inputs.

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
#Count every letter in the magazine in a hash map. Then walk the note, and for each letter make sure the map still has
#one available, and use it up by subtracting 1. If any letter runs out, return False.
#O(m + n) time, O(1) space for 26 letters. Brute force would remove each used letter from the magazine string, that's
#O(n * m) and easy to get right, but counting is linear.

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
#Hash set. Go through the array, if the number is already in the set we found a duplicate, otherwise add it.
#O(n) time, O(n) space. Sorting first and comparing neighbors is O(n log n) time with O(1) extra space and is easy to write,
#so it's a good answer if memory is the concern, the set just drops the time to linear.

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
#Count frequencies with a hash map, then bucket sort: make an array where the INDEX is a frequency and the value is the list
#of numbers with that frequency. A number can appear at most n times so the array only needs n + 1 slots.
#Then walk the buckets from the highest frequency down and collect numbers until we have k.
#O(n) time, O(n) space. Sorting the counts is O(n log n), and a min heap of size k is O(n log k), both are fine and
#simpler to code, bucket sort is the one that hits linear time.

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
from typing import List
from collections import Counter
import heapq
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
from typing import List
from collections import Counter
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
#Two passes. First pass counts every character in a hash map. Second pass walks the string left to right and returns the
#first index whose character has count 1. The second pass is over the STRING, not the map, so we keep original order.
#O(n) time, O(1) space for 26 letters. Brute force checking each char against the rest of the string is O(n^2)
#and easy to get right, the map is what makes it linear.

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
from typing import Optional
from collections import deque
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
#Put nums1 in a set, then walk nums2 and add anything that's also in the set to a result set. Using a result set handles
#duplicates automatically.
#O(n + m) time, O(n + m) space. Sorting both and using two pointers is O(n log n + m log m) with less extra space,
#fine baseline, but sets give us O(1) membership lookups.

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
#Count nums1 in a hash map. Then walk nums2, and whenever a number still has a count above 0, add it to the result
#and subtract 1 from its count. That naturally caps each value at the minimum of its two counts.
#O(n + m) time, O(n) space. Sort + two pointers is O(n log n + m log m) with O(1) extra space,
#great if the arrays are already sorted or memory is tight.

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
from typing import List
from collections import Counter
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
#Two hash maps, s -> t and t -> s. Walk both strings together. If a char in s already maps to something other than the
#current t char, or a char in t already maps back to something other than the current s char, it's not isomorphic.
#We need BOTH directions because the mapping has to be one to one.
#O(n) time, O(1) space for a fixed alphabet. One map alone is not enough, "ab" vs "aa" would wrongly pass if we only check s -> t.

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
#Hash set toggle. If the number isn't in the set, add it. If it is, remove it, since we found its pair. Everything that
#appears twice cancels out, so the only element left in the set is the answer.
#O(n) time, O(n) space. Brute force counting each number is O(n^2) and the easiest to get right. If the follow up asks for
#O(1) space, XOR all the numbers: a ^ a = 0 and a ^ 0 = a, so every pair cancels and only the single number remains.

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
#Parse every transaction and group them by name in a hash map. Then for each transaction: if amount > 1000 it's invalid,
#otherwise scan only the transactions with the SAME name and look for a different city within 60 minutes.
#Grouping by name means we never compare people who don't match.
#O(n^2) worst case when everyone shares a name, but usually much better. Brute force comparing every pair is also O(n^2)
#and is the baseline, grouping just cuts the comparisons down to same-name pairs.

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
from typing import List
from collections import defaultdict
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
from typing import List
from collections import defaultdict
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
from typing import List
from collections import defaultdict
from collections import Counter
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
#Hash map + doubly linked list. The hash map gives O(1) lookup from key to its node. The doubly linked list keeps the
#nodes in usage order: least recent at the left end, most recent at the right end. Doubly linked so we can remove a node
#from the middle in O(1) when it gets used again. Dummy left and right nodes avoid null edge cases.
#O(1) for both get and put, O(capacity) space. Python's OrderedDict does this in a few lines with move_to_end and
#popitem(last=False), that's a fine shortcut, but the interviewer usually wants to see the manual version.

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
#Array of buckets with chaining. A hash function (key % size) picks which bucket a key lives in, and each bucket is a small
#list of [key, value] pairs. Different keys can land in the same bucket (collision), so inside a bucket we scan for the exact key.
#Average O(1) per operation, worst case O(n) if everything collides into one bucket. A direct address array of size 10^6 + 1
#gives true O(1) with no collisions and is the easiest to get right, but it wastes a lot of memory,
#chaining uses space proportional to the number of keys.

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
