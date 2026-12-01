

# ####################################################################################################
# FILE: backtracking_1.py
# ####################################################################################################

#BACKTRACKING - Solutions
#Big idea: build every answer ONE CHOICE AT A TIME. Make a choice, explore it recursively (DFS), then UNDO the choice so we can try the next one.
#Backtracking = recursive DFS where we can REVERSE a choice after exploring it.
#At each step, try every valid next choice. Prune early: if a choice breaks a constraint, skip that branch.
#Common uses: Sudoku, Word Search, subsets, combinations, permutations, and constraint problems like N-Queens.
#Why a path (a list we push to and pop from) and not a stack: path holds the current solution we're building,
#a stack tracks the nodes still waiting to be explored (like in an iterative graph or tree traversal).
#Time complexity template: backtracking explores a decision tree, so it's exponential, roughly (number of choices per step) ^ (depth of the tree).
#
#Backtracking template (mine):
#    def backtracking(self, n: int) -> List[str]:
#        ans = []  # empty list
#
#        def dfs(start_index, path, [...additional states]):
#            # base case is leaf means reached solution, store a COPY of path otherwise we'd overwrite all our answers
#            if is_leaf(start_index):
#                ans.append(path[:])  # add a copy of the path to the result
#                return
#            # each step try all valid next choices or edges from the current case
#            for edge in get_edges(start_index, [...additional states]):
#                # prune if needed
#                if not is_valid(edge):
#                    continue
#
#                path.add(edge)  # make the choice
#                # update stuff
#                if additional_states:
#                    update([...additional states])
#
#                dfs(start_index + len(edge), path, [...additional states])  # explore it
#
#                # revert additional states if necessary, e.g. permutations
#                path.pop()  # undo the choice
#
#Layout for every problem: restate -> clarifying questions -> strategy -> edge cases -> pseudocode -> 1st solution -> logic recap -> time/space ->
#interview follow ups -> then the alternate solutions the same way.


# ======================================================================================================
#1. Subsets (LC 78)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of unique integers, and I need to return every possible subset, the whole power set,
# including the empty subset and the full array itself, with no duplicate subsets."

#2. Clarifying questions
#Should the elements inside each subset follow the original input order, or can they come in any order? (My approach keeps input order, which also makes subsets easy to compare.)
#How large can n get, and do you need all the subsets in memory at once, or could I yield them one at a time? (There are 2^n subsets, so memory explodes fast and a generator would stream them.)
#Is it fine to return lists of lists, or would another representation, like bitmasks, be more useful downstream?

#3. Strategy/method, trade offs
#Chosen strategy: Backtracking + start_index and path, because every partial path is a valid subset.
#Why it fits: Each element can either be included or skipped, and every combination of choices produces a unique subset.
#Alternative: Include/exclude recursion, iteration, or bitmasks also work, but start_index backtracking is easier to reuse and avoids bit manipulation.
#Trade-offs: Flexible and easy to control, but generates 2^n subsets, with O(n * 2^n) time for copying and O(n) recursion space.

#4. Edge cases
#Empty array -> the only subset is [] so the answer is [[]].
#Single element [0] -> [[], [0]].
#Negative or zero values -> no effect, we never compare values, only positions.
#Saving path[:] (a copy) and not path itself -> otherwise every saved subset would point to the same list and end up empty at the end.

#PSEUDOCODE
# FUNCTION subsets(nums)
#     results = [] #list of all subsets
#
#     # BACKTRACK helper: path is the subset being built, start_index is the first element we're allowed to pick next
#     FUNCTION backtrack(start_index, path)
#         ADD COPY OF path TO results #every path is a valid subset, so save it right away (not only at the leaves)
#
#         FOR i FROM start_index TO len(nums) - 1 #try each remaining element as the next one
#             ADD nums[i] TO path #choose it
#             CALL backtrack(i + 1, path) #explore, only elements AFTER i are allowed so no repeats
#             REMOVE last element FROM path #undo the choice so we can try the next element
#
#     CALL backtrack(0, []) #start with an empty subset
#     RETURN results

from typing import List

#1st solution- Backtracking with a start_index (every path is an answer)
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * 2^n), Space: O(n) recursion depth (not counting the output)
        res = []  #list that stores all the subsets

        def backtrack(start_index, path):  #path = the subset we're building right now, start_index = the first element we're allowed to pick
            res.append(path[:])  #EVERY path is a valid subset, so save it now. path[:] is a COPY, path itself keeps changing

            for i in range(start_index, len(nums)):  #try each remaining element as the next element of the subset
                path.append(nums[i])  #choose nums[i]
                backtrack(i + 1, path)  #explore with only the elements after i, so we never reuse nums[i] or build the same subset in another order
                path.pop()  #undo the choice so the next loop iteration can try a different element

        backtrack(0, [])  #start with an empty path from the first element
        return res

# 1st Solution Logic:
# - Every path is a subset, so save a copy at the start of every call.
# - Loop i from start_index: choose nums[i], recurse with i + 1, pop.
# - Moving forward only means no reused elements and no reordered duplicates.
# Tracing [1,2,3]: save [], pick 1 -> save [1], pick 2 -> save [1,2], pick 3 -> save [1,2,3], pop 3, pop 2, pick 3 -> save [1,3], pop 3, pop 1, pick 2 -> save [2], pick 3 -> save [2,3], pop, pop, pick 3 -> save [3]. That's all 8 subsets.

#- Time: O(n * 2^n)  There are 2^n subsets in total, and copying each one into the result costs up to n.
#- Space: O(n)  The recursion goes at most n deep and the path holds at most n elements, not counting the output list itself.

# Interview follow ups on the 1st solution:
# Q: Why save path[:] and not path?
# A: path is one list that keeps changing, so I save a copy before backtracking changes it.

#2nd Solution- Include / Exclude Decision Tree
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * 2^n), Space: O(n) recursion depth
        res = []

        def backtrack(i, path):  #i = the element we're deciding about right now
            if i == len(nums):  #base case: we've decided include or exclude for every element, this is a leaf
                res.append(path[:])  #save a copy of the finished subset
                return

            path.append(nums[i])  #choice 1: INCLUDE nums[i]
            backtrack(i + 1, path)
            path.pop()  #undo the include so we can try the other choice

            backtrack(i + 1, path)  #choice 2: EXCLUDE nums[i], the path is unchanged

        backtrack(0, [])
        return res

# 2nd Solution Logic:
# - At each index, two choices: include nums[i] or skip it.
# - A leaf (i == len(nums)) is one finished subset, so save a copy.
# - 2^n leaves.
# Tracing [1,2]: include 1, include 2 -> [1,2]. include 1, exclude 2 -> [1]. exclude 1, include 2 -> [2]. exclude 1, exclude 2 -> []. Four subsets.

#- Time: O(n * 2^n)  There are 2^n leaves, and copying each finished subset costs up to n.
#- Space: O(n)  The recursion goes n levels deep, and the path holds at most n elements, not counting the output.

# Interview follow ups on the 2nd solution:
# Q: How is this different from the loop version?
# A: This makes an explicit include-or-exclude choice for every element and saves only at the leaves.

#3rd Solution- Iterative (build the subsets up one element at a time)
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * 2^n), Space: O(1) extra besides the output
        res = [[]]  #start with just the empty subset
        for num in nums:  #take the elements one at a time
            res += [subset + [num] for subset in res]  #every existing subset spawns a new one that also contains num, so the list doubles each time
        return res

# 3rd Solution Logic:
# - Start with [[]].
# - For each num, add a copy of every existing subset with num appended. The list doubles each step.
# Tracing [1,2,3]: [[]] -> [[],[1]] -> [[],[1],[2],[1,2]] -> adding 3 to each gives all 8 subsets.

#- Time: O(n * 2^n)  The final list has 2^n subsets, and each is built by copying up to n elements.
#- Space: O(1)  No recursion and no extra structures besides the output list.

# Interview follow ups on the 3rd solution:
# Q: When would you use this version?
# A: When I want a short iterative solution and don't need to prune branches.

# ======================================================================================================
#2. Combination Sum (LC 39)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of distinct positive integers and a target, and I need to return ALL the unique combinations of those numbers that add up to the target,
# where the same number can be used as many times as I want."

#2. Clarifying questions
#Am I allowed to sort or modify the candidates array? (Sorting lets me stop a loop early the moment a number is too big.)
#Do you want every combination listed, or only HOW MANY there are, or just whether one exists? (Counting is a DP problem and much faster, listing needs backtracking.)
#How big can the target be compared to the smallest candidate? (The depth of the recursion is about target / smallest candidate, so a huge target with a tiny candidate means a huge answer.)

#3. Strategy/method, trade offs
#Chosen strategy: Backtracking + start_index and remaining target, because I need to list every valid combination. Recurse with the same index to allow reuse.
#Why it fits: I need to explore different combinations while tracking how much of the target is left, and reusing the index allows repeated candidates.
#Alternative: Include/skip recursion or dynamic programming, but DP is less direct when I need to return the actual combinations.
#Trade-offs: Builds combinations directly and supports pruning, but the search can be exponential and recursion depth depends on the target.

#4. Edge cases
#No combination possible, like [2] and target 1 -> the result is an empty list.
#Target equals a candidate -> that single candidate is a combination.
#Same number repeated, like [2,2,3] for target 7 -> allowed, that's why the recursion stays on index i.
#Candidates bigger than the target -> they get pruned immediately (remaining goes negative).

#PSEUDOCODE
# FUNCTION combinationSum(candidates, target)
#     results = [] #list of all combinations that add up to target
#
#     # BACKTRACK helper: path is the combination so far, remaining is how much is left to reach the target
#     FUNCTION backtrack(start_index, path, remaining)
#         IF remaining == 0 THEN #1st rule, we hit the target exactly
#             ADD COPY OF path TO results
#             RETURN
#         IF remaining < 0 THEN #we overshot, this branch can't work
#             RETURN
#
#         FOR i FROM start_index TO len(candidates) - 1 #only candidates at or after start_index, so no reordered duplicates
#             ADD candidates[i] TO path #choose it
#             CALL backtrack(i, path, remaining - candidates[i]) #i, NOT i + 1, because the same number can be reused
#             REMOVE last element FROM path #undo
#
#     CALL backtrack(0, [], target)
#     RETURN results

from typing import List

#1st solution- Backtracking with start_index and remaining
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # Time: O(N^(T/M)), Space: O(T/M) recursion depth, where N = len(candidates), T = target, M = smallest candidate
        res = []  #list of all valid combinations

        def backtrack(start_index, path, remaining):  #remaining is our additional state: how much we still need to add up to the target
            if remaining == 0:  #base case: the numbers in path add up to the target exactly
                res.append(path[:])  #save a COPY, path keeps changing
                return
            if remaining < 0:  #prune: we overshot (all candidates are positive, so adding more only makes it worse)
                return

            for i in range(start_index, len(candidates)):  #only look at candidates from start_index on, so [2,3] and [3,2] aren't both built
                path.append(candidates[i])  #choose candidates[i]
                backtrack(i, path, remaining - candidates[i])  #explore with i (not i + 1) because we're allowed to reuse the same number. remaining is passed by value so it needs no manual revert
                path.pop()  #undo the choice so we can try the next candidate

        backtrack(0, [], target)  #start with an empty path, from the first candidate, needing the full target
        return res

# 1st Solution Logic:
# - Track remaining = target - sum(path). remaining == 0 -> save a copy. remaining < 0 -> stop.
# - Loop from start_index: choose candidates[i], recurse with i (reuse allowed), pop.
# - start_index only moves forward, so no reordered duplicates.
# Tracing [2,3,6,7], target 7: pick 2 (5 left), 2 (3 left), 2 (1 left), 2 -> -1 overshoot. back up: 3 -> -2 overshoot... eventually 2,2,3 -> 0 save [2,2,3]. Then 7 -> 0 save [7]. Result [[2,2,3],[7]].

#- Time: O(N^(T/M))  Each level can branch into up to N candidates, and the recursion can go as deep as T / M levels (using the smallest candidate every time), so the tree is exponential in that depth.
#- Space: O(T/M)  The recursion depth and the path are at most T / M long, not counting the output.

# Interview follow ups on the 1st solution:
# Q: Why recurse with i instead of i + 1?
# A: Reusing a candidate is allowed, so the next call must be able to choose it again.

#2nd Solution- Sort + Prune with break
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # Time: O(N^(T/M)) but prunes much more, Space: O(T/M)
        candidates = sorted(candidates)  #sorted copy, so we can stop early and we don't modify the caller's list
        res = []

        def backtrack(start_index, path, remaining):
            if remaining == 0:  #hit the target exactly
                res.append(path[:])
                return

            for i in range(start_index, len(candidates)):
                if candidates[i] > remaining:  #this candidate is too big, and since it's sorted EVERY later one is too big too
                    break  #so stop the whole loop, not just this iteration
                path.append(candidates[i])
                backtrack(i, path, remaining - candidates[i])  #i again, we can reuse the number
                path.pop()

        backtrack(0, [], target)
        return res

# 2nd Solution Logic:
# - Same, but sort first.
# - If candidates[i] > remaining, break (everything after is bigger too).
# Tracing [2,3,6,7], target 7: at remaining 7 try 2, 3, 6, 7. At remaining 1 (after 2,2,2) the first candidate 2 > 1, so break right away instead of testing all four.

#- Time: O(N^(T/M))  The worst case is the same exponential bound, but breaking early removes a lot of dead branches in practice. (Sorting adds O(N log N), which is negligible.)
#- Space: O(T/M)  Same recursion depth and path length as before.

# Interview follow ups on the 2nd solution:
# Q: Why use break instead of continue?
# A: Candidates are sorted, so once one is too large, every later candidate is too large too.

#3rd Solution- Include / Skip Decision Tree
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # Time: O(N^(T/M)), Space: O(T/M)
        res = []

        def backtrack(i, path, remaining):  #i = the candidate we're deciding about right now
            if remaining == 0:  #hit the target
                res.append(path[:])
                return
            if i == len(candidates) or remaining < 0:  #no candidates left to decide on, or we overshot
                return

            path.append(candidates[i])  #choice 1: use candidates[i] ...
            backtrack(i, path, remaining - candidates[i])  #... and stay on i, because we may use it again
            path.pop()  #undo

            backtrack(i + 1, path, remaining)  #choice 2: stop using candidates[i] for good and move to the next candidate

        backtrack(0, [], target)
        return res

# 3rd Solution Logic:
# - Two choices per candidate: use it (stay on i) or skip it for good (i + 1).
# - remaining == 0 -> save. Out of candidates or negative -> stop.

#- Time: O(N^(T/M))  The tree has depth up to T / M + N and branches in two ways, which is still exponential in T / M.
#- Space: O(T/M)  The recursion depth is bounded by the path length plus the number of candidates skipped.

# Interview follow ups on the 3rd solution:
# Q: Why is this not the preferred approach?
# A: Include/skip is valid, but the loop version makes it easier to skip impossible choices early.

# ======================================================================================================
#3. Combination Sum II (LC 40)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of positive integers that CAN contain duplicates, and a target, and I need to return all the unique combinations that add up to the target,
# where each element of the array can only be used once."

#2. Clarifying questions
#Am I allowed to sort or modify the input array? (Sorting is what makes duplicate skipping easy, and I'd sort a copy to be safe.)
#Do you want every combination listed, or only the count? (Listing needs backtracking, counting unique combinations is trickier and still needs the same dedupe logic.)
#How many duplicates do I expect, and is the array large? (Lots of duplicates make the dedupe step matter a lot for performance.)

#3. Strategy/method, trade offs
#Chosen strategy: Backtracking + sorting, start_index, and remaining target, because each element can be used once and duplicate combinations must be skipped.
#Why it fits: Sorting groups duplicate values together, allowing me to skip repeated choices at the same recursion level while tracking the remaining target.
#Alternative: A frequency map or removing duplicates with a set afterward, but both add bookkeeping or generate duplicate results first.
#Trade-offs: Avoids duplicate branches, but sorting adds O(n log n) time and the search can still be exponential.

#4. Edge cases
#All elements the same, like [1,1,1,1] with target 2 -> only one combination [1,1], not many.
#Valid combination that uses the same VALUE twice, like [1,1,6] for target 8 -> allowed, because they're different elements.
#No combination possible -> empty list.
#Candidates bigger than the target -> the sorted break prunes them immediately.

#PSEUDOCODE
# FUNCTION combinationSum2(candidates, target)
#     SORT candidates #so equal values are adjacent
#     results = []
#
#     FUNCTION backtrack(start_index, path, remaining)
#         IF remaining == 0 THEN #hit the target
#             ADD COPY OF path TO results
#             RETURN
#
#         FOR i FROM start_index TO len(candidates) - 1
#             IF candidates[i] > remaining THEN BREAK #sorted, so everything after is too big too
#             IF i > start_index AND candidates[i] == candidates[i - 1] THEN CONTINUE #skip duplicate at the SAME level
#             ADD candidates[i] TO path #choose it
#             CALL backtrack(i + 1, path, remaining - candidates[i]) #i + 1 because each element is used once
#             REMOVE last element FROM path #undo
#
#     CALL backtrack(0, [], target)
#     RETURN results

from typing import List

#1st solution- Sort + Skip Duplicates at the Same Level
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Time: O(2^n), Space: O(n) recursion depth
        candidates = sorted(candidates)  #sorted copy: duplicates become neighbors, and we don't modify the caller's list
        res = []

        def backtrack(start_index, path, remaining):
            if remaining == 0:  #hit the target exactly
                res.append(path[:])  #save a copy
                return

            for i in range(start_index, len(candidates)):
                if candidates[i] > remaining:  #too big, and everything after it in the sorted list is too big too
                    break
                if i > start_index and candidates[i] == candidates[i - 1]:  #same value as the previous choice AT THIS LEVEL, it would rebuild the same combinations, skip it
                    continue
                path.append(candidates[i])  #choose it
                backtrack(i + 1, path, remaining - candidates[i])  #i + 1 because every element can only be used once
                path.pop()  #undo the choice

        backtrack(0, [], target)
        return res

# 1st Solution Logic:
# - Sort, then same as Combination Sum but recurse with i + 1 (each element once).
# - Skip candidates[i] if i > start_index and it equals candidates[i - 1] (duplicate at the same level).
# - Break when candidates[i] > remaining.
# Tracing [1,1,2], target 3: sorted [1,1,2]. Level 0: pick 1 (index 0) -> level 1: pick 1 (index 1, i > start_index? start_index is 1 so i == start_index, allowed) -> remaining 1, then pick 2 -> too big, break. back: pick 2 -> [1,2] saves. Back at level 0, i=1 is a duplicate of i=0 -> skip. i=2: pick 2 -> remaining 1, nothing fits. Result [[1,2]].

#- Time: O(2^n)  Each element is either used or skipped, so there are at most 2^n branches, and sorting adds O(n log n) which is negligible.
#- Space: O(n)  The recursion goes at most n deep and the path holds at most n numbers, not counting the output.

# Interview follow ups on the 1st solution:
# Q: Why skip duplicates only when i > start_index?
# A: This skips duplicate choices at the same recursion level but still allows using the same value at a deeper level.

#2nd Solution- Frequency Map (Counter), choose a value up to its count
from collections import Counter

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Time: O(2^n), Space: O(n)
        counter = Counter(candidates)  #value -> how many copies we have
        values = sorted(counter)  #the distinct values in increasing order
        res = []

        def backtrack(start_index, path, remaining):
            if remaining == 0:  #hit the target
                res.append(path[:])
                return

            for i in range(start_index, len(values)):  #loop over DISTINCT values, so duplicates can't repeat a choice
                value = values[i]
                if value > remaining:  #sorted distinct values, everything after is too big
                    break
                if counter[value] == 0:  #we've used every copy of this value on the current path
                    continue
                counter[value] -= 1  #use one copy (this is the additional state we have to revert)
                path.append(value)
                backtrack(i, path, remaining - value)  #stay on i because there might be more copies of the same value left
                path.pop()  #undo the choice
                counter[value] += 1  #revert the additional state, give the copy back

        backtrack(0, [], target)
        return res

# 2nd Solution Logic:
# - Counter of value -> copies. Loop over distinct values from start_index.
# - Use one copy (count -= 1), recurse with i, pop, give the copy back (count += 1).
# Tracing [1,1,2], target 3: values [1,2], counts {1:2, 2:1}. Choose 1 (count 1 left) -> choose 1 again (0 left) -> remaining 1, value 2 > 1 break. back: choose 2 -> [1,2] saves. Then choose 2 at the top -> [2] remaining 1 -> nothing. Result [[1,2]].

#- Time: O(2^n)  Same exponential bound, the number of combinations is limited by the counts of each distinct value.
#- Space: O(n)  The counter holds at most n entries, and the recursion depth is at most n.

# Interview follow ups on the 2nd solution:
# Q: Why restore the count after recursion?
# A: The count is shared state, so each branch must restore it before the next branch runs.

#3rd Solution- Generate Everything, Dedupe with a Set (baseline)
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Time: O(2^n * n), Space: O(2^n * n) in the worst case for the set
        candidates = sorted(candidates)  #sorted so identical combinations always produce the same tuple
        res = set()  #set of tuples, so duplicate combinations collapse into one

        def backtrack(start_index, path, remaining):
            if remaining == 0:
                res.add(tuple(path))  #lists aren't hashable, tuples are
                return
            for i in range(start_index, len(candidates)):
                if candidates[i] > remaining:
                    break
                path.append(candidates[i])
                backtrack(i + 1, path, remaining - candidates[i])  #each element once
                path.pop()

        backtrack(0, [], target)
        return [list(combo) for combo in res]  #convert the tuples back to lists

# 3rd Solution Logic:
# - Normal backtracking on the sorted array, storing results as tuples in a set to dedupe.
# - Correct, but it explores duplicate branches.

#- Time: O(2^n * n)  The same branches are explored multiple times when there are duplicates, and building a tuple for each result costs O(n).
#- Space: O(2^n * n)  The set can hold every distinct combination, each up to n long.

# Interview follow ups on the 3rd solution:
# Q: Why is this version less efficient?
# A: It explores duplicate branches first and removes duplicate answers only afterward.

# ======================================================================================================
#4. Letter Combinations of a Phone Number (LC 17)
# ======================================================================================================

#1. Restate the problem
#"So we're given a string of digits, and I need to return all the possible letter combinations those digits could represent on a phone keypad, where each digit maps to a few letters."

#2. Clarifying questions
#How long can the digit string get, and do you need all the combinations in memory at once? (The output can be up to 4^n strings, so for long inputs I'd generate them lazily.)
#How should I handle invalid characters, like 0, 1, or a letter in the input? (Skip them, raise an error, or treat them as no letters?)
#Is the keypad mapping fixed, or could it be a different layout I'm given? (I'd pass the mapping in as a dictionary so it isn't hard coded.)

#3. Strategy/method, trade offs
#Chosen strategy: Backtracking + a digit index and path, because each digit contributes one letter.
#Why it fits: Each digit creates multiple letter choices, and I need to explore every possible combination by choosing one letter per digit.
#Alternative: Iterative expansion or itertools.product, but backtracking is easier to extend with constraints or pruning.
#Trade-offs: Simple and flexible, but can generate up to 4^n combinations and uses O(n) recursion space.

#4. Edge cases
#Empty digits -> return [] (not [""]).
#Single digit, like "2" -> ["a","b","c"].
#Digits 7 and 9 -> 4 letters each, so the answer is bigger.
#Repeated digits, like "22" -> every pair from "abc" x "abc", including "aa".

#PSEUDOCODE
# FUNCTION letterCombinations(digits)
#     IF digits is empty THEN RETURN [] #no digits means no combinations
#     phone = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
#     results = []
#
#     # BACKTRACK helper: index is which digit we're picking a letter for, path holds the letters picked so far
#     FUNCTION backtrack(index, path)
#         IF index == len(digits) THEN #base case, we picked a letter for every digit
#             ADD join(path) TO results #turn the letters into a string and save it
#             RETURN
#
#         FOR each letter IN phone[digits[index]] #every letter this digit can be
#             ADD letter TO path #choose it
#             CALL backtrack(index + 1, path) #move on to the next digit
#             REMOVE last letter FROM path #undo so the next letter can be tried
#
#     CALL backtrack(0, [])
#     RETURN results

from typing import List

#1st solution- Backtracking over the Digit Index
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Time: O(4^n * n), Space: O(n) recursion depth (not counting the output)
        if not digits:  #no digits means no combinations, return [] and not [""]
            return []

        phone = {  #each digit maps to its keypad letters
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        res = []  #all finished combinations

        def backtrack(index, path):  #index = which digit we're choosing a letter for, path = the letters chosen so far
            if index == len(digits):  #base case: we chose a letter for every digit, this is a complete combination
                res.append("".join(path))  #join the letters into one string (a new string, so no copy issue like with lists)
                return

            for letter in phone[digits[index]]:  #try every letter the current digit can stand for
                path.append(letter)  #choose it
                backtrack(index + 1, path)  #move on to the next digit
                path.pop()  #undo the choice so the next letter can be tried

        backtrack(0, [])  #start at the first digit with an empty path
        return res

# 1st Solution Logic:
# - index = which digit we're on. Loop over that digit's letters: choose, recurse with index + 1, pop.
# - index == len(digits) -> join the path and save. Empty digits -> [].
# Tracing "23": index 0 digit 2 -> 'a' -> index 1 digit 3 -> 'd','e','f' saves "ad","ae","af". pop 'a', choose 'b' -> "bd","be","bf". then 'c' -> "cd","ce","cf". Nine strings.

#- Time: O(4^n * n)  There can be up to 4^n combinations (digits 7 and 9 have 4 letters), and building each string with join costs O(n).
#- Space: O(n)  The recursion goes n levels deep and the path holds n letters, not counting the output list.

# Interview follow ups on the 1st solution:
# Q: Why save ''.join(path) instead of path[:]?
# A: Joining creates a new string, so later changes to path cannot change the saved answer.

#2nd Solution- Iterative (expand the list one digit at a time)
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Time: O(4^n * n), Space: O(4^n * n) for the intermediate lists
        if not digits:
            return []
        phone = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        res = [""]  #start with one empty combination to build on
        for digit in digits:  #process the digits left to right
            res = [prefix + letter for prefix in res for letter in phone[digit]]  #every combination so far gets extended by each letter of this digit
        return res

# 2nd Solution Logic:
# - Start with [""].
# - For each digit, extend every existing string with each letter of that digit.
# Tracing "23": [""] -> ["a","b","c"] -> ["ad","ae","af","bd","be","bf","cd","ce","cf"].

#- Time: O(4^n * n)  The final list has up to 4^n strings of length n, and building them costs about that much.
#- Space: O(4^n * n)  We hold the full list at every step, and the last list is the output itself.

# Interview follow ups on the 2nd solution:
# Q: When would you use the iterative version?
# A: When I want to avoid recursion and the number of combinations is manageable.

#3rd Solution- itertools.product (Cartesian product in one line)
import itertools

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Time: O(4^n * n), Space: O(4^n * n)
        if not digits:
            return []
        phone = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        return ["".join(combo) for combo in itertools.product(*(phone[d] for d in digits))]  #product of the letter groups = every way to pick one letter from each digit

# 3rd Solution Logic:
# - It's a Cartesian product: itertools.product(*letter_groups), then join each tuple.

#- Time: O(4^n * n)  There are up to 4^n tuples, and joining each costs O(n).
#- Space: O(4^n * n)  The result list holds all combinations (the product itself is lazy, so only the output is stored).

# Interview follow ups on the 3rd solution:
# Q: What is this problem doing conceptually?
# A: It generates the Cartesian product by choosing one letter for each digit.

# ======================================================================================================
#5. Permutations (LC 46)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of distinct integers, and I need to return all the possible permutations, meaning every way to arrange all of the numbers in a different order."

#2. Clarifying questions
#Does the order of the permutations in the output matter, like lexicographic order? (Any order is easier, but sorted order would change how I generate them.)
#Am I allowed to modify the input array, even temporarily? (Swapping in place is the memory friendly approach, but it touches the caller's list.)
#What if the input could contain duplicates? (The unique permutations then need extra dedupe logic, that's Permutations II.)

#3. Strategy/method, trade offs
#Chosen strategy: Backtracking + a path and used array, because each number appears once but can be placed in any order.
#Why it fits: Order matters, so every unused number can be the next choice, and I need to track which numbers are already in the current permutation.
#Alternative: Swap elements in place, but that temporarily modifies the input; the used array is easier to track.
#Trade-offs: Keeps the input unchanged, but uses O(n) extra space and generates n! permutations.

#4. Edge cases
#Single element [1] -> [[1]].
#Two elements [0,1] -> [[0,1],[1,0]].
#Empty array -> [[]], one way to arrange nothing (not required by the constraints, but a good thing to mention).
#Forgetting to reset used[i] after the recursion -> later branches would think numbers are still taken and miss permutations.

#PSEUDOCODE
# FUNCTION permute(nums)
#     results = [] #all permutations
#     used = array of len(nums) filled with False #additional state: which numbers are already in the path
#
#     # BACKTRACK helper: path is the arrangement being built so far
#     FUNCTION backtrack(path)
#         IF len(path) == len(nums) THEN #base case, every number is placed
#             ADD COPY OF path TO results
#             RETURN
#
#         FOR i FROM 0 TO len(nums) - 1 #order matters, so every index is a candidate each time
#             IF used[i] THEN CONTINUE #this number is already in the path, skip it
#             SET used[i] = True #mark it taken
#             ADD nums[i] TO path #choose it
#             CALL backtrack(path)
#             REMOVE last element FROM path #undo the choice
#             SET used[i] = False #revert the additional state so other branches can use it
#
#     CALL backtrack([])
#     RETURN results

from typing import List

#1st solution- Backtracking with a used array
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * n!), Space: O(n) (recursion depth, path, and used array)
        res = []  #all finished permutations
        used = [False] * len(nums)  #additional state: used[i] is True if nums[i] is already in the path

        def backtrack(path):  #path = the arrangement we're building
            if len(path) == len(nums):  #base case: every number is placed, so the path is a full permutation
                res.append(path[:])  #save a COPY, path keeps changing
                return

            for i in range(len(nums)):  #order matters, so every index can be the next element (not just indexes after a start)
                if used[i]:  #this number is already somewhere in the path, we can't use it twice
                    continue
                used[i] = True  #mark it as taken (update the additional state)
                path.append(nums[i])  #choose it
                backtrack(path)  #fill the next position
                path.pop()  #undo the choice
                used[i] = False  #revert the additional state, so other branches can use nums[i] again

        backtrack([])  #start with an empty path
        return res

# 1st Solution Logic:
# - used[i] tracks which numbers are already in the path.
# - Loop over ALL indexes (order matters): skip used, mark used, choose, recurse, pop, unmark.
# - len(path) == n -> save a copy.
# Tracing [1,2,3]: choose 1 -> choose 2 -> choose 3 -> save [1,2,3]. pop 3, pop 2, choose 3 -> choose 2 -> save [1,3,2]. pop all, choose 2 -> choose 1 -> choose 3 -> save [2,1,3] ... six permutations in total.

#- Time: O(n * n!)  There are n! permutations, and copying each one into the result costs O(n). (The recursion tree has about e * n! nodes in total.)
#- Space: O(n)  The recursion goes n levels deep, and the path and used array each hold n entries, not counting the output.

# Interview follow ups on the 1st solution:
# Q: Why do permutations need a used array?
# A: Any unused number can go in the next position, so I need to track which numbers are already in the current permutation.

#2nd Solution- Swap in Place (no used array)
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * n!), Space: O(n) recursion depth
        res = []

        def backtrack(start_index):  #positions before start_index are already fixed, we're choosing who goes AT start_index
            if start_index == len(nums):  #base case: every position is fixed
                res.append(nums[:])  #save a COPY of the current arrangement
                return

            for i in range(start_index, len(nums)):  #any of the not-yet-fixed numbers can go at start_index
                nums[start_index], nums[i] = nums[i], nums[start_index]  #choose: swap nums[i] into position start_index
                backtrack(start_index + 1)  #fix the next position
                nums[start_index], nums[i] = nums[i], nums[start_index]  #undo: swap back to restore the array for the next choice

        backtrack(0)
        return res

# 2nd Solution Logic:
# - Positions before start_index are fixed. Swap nums[i] into start_index, recurse, swap back.
# - start_index == n -> save a copy of nums.
# Tracing [1,2,3]: start 0: swap(0,0) -> [1,2,3] start 1: swap(1,1) -> start 2 -> save [1,2,3]; swap(1,2) -> [1,3,2] -> save [1,3,2]. back at start 0: swap(0,1) -> [2,1,3] -> ... six permutations.

#- Time: O(n * n!)  n! permutations, each copied at a cost of O(n).
#- Space: O(n)  Just the recursion depth, there's no used array and no path, the array itself is the path.

# Interview follow ups on the 2nd solution:
# Q: Why swap back after recursion?
# A: It restores the array so the next branch starts from the original state.

#3rd Solution- Iterative (insert each number into every position)
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * n!), Space: O(n * n!)
        res = [[]]  #start with the one empty arrangement
        for num in nums:  #add the numbers one at a time
            new_res = []
            for perm in res:  #every arrangement so far...
                for i in range(len(perm) + 1):  #...can take the new number in any position, including both ends
                    new_res.append(perm[:i] + [num] + perm[i:])  #insert num at position i
            res = new_res
        return res

# 3rd Solution Logic:
# - Start with [[]].
# - For each num, insert it at every position of every existing permutation.
# Tracing [1,2,3]: [[]] -> [[1]] -> [[2,1],[1,2]] -> insert 3 into each of those at 3 positions -> 6 permutations.

#- Time: O(n * n!)  The final list has n! permutations, each built by copying up to n elements.
#- Space: O(n * n!)  We keep the full list of arrangements at every step.

# Interview follow ups on the 3rd solution:
# Q: When is backtracking better than generating every permutation?
# A: When constraints let me reject a partial path before building a full permutation.

# ======================================================================================================
#6. Generate Parentheses (LC 22)
# ======================================================================================================

#1. Restate the problem
#"We're given n pairs of parentheses, and I need to return every combination that is correctly balanced.
# Each opening parenthesis must have a matching closing parenthesis, and an opening one must come first."

#2. Clarifying questions
#What is the maximum value of n? (This affects how many combinations we need to generate.)
#Does the order of the returned combinations matter? (Usually it does not, so I can return them in the order DFS generates them.)
#Can n be 0? (If so, the result would be [""], since there is one valid way to use zero pairs.)

#3. Strategy/method, trade offs
#Chosen strategy: Backtracking + open_count and close_count, because I can build only valid prefixes.
#Why it fits: Each parenthesis choice affects whether the string stays balanced, so I need to undo choices and explore different valid combinations.
#Alternative: Generate every string of length 2n and filter invalid ones, but that explores many strings that can never be valid.
#Trade-offs: Only explores valid combinations, but the number of combinations still grows quickly as n increases.

#4. Edge cases
#n = 1 -> ["()"].
#n = 0, if allowed -> [""].
#Never add ")" when close_count == open_count, because it would create an invalid prefix.
#Never add more than n opening or closing parentheses.
#Save "".join(path) at the base case because path is reused and changed during backtracking.

#PSEUDOCODE
# FUNCTION generateParenthesis(n)
#     results = []
#
#     FUNCTION backtrack(path, open_count, close_count)
#         IF open_count == n AND close_count == n THEN
#             ADD JOIN(path) TO results #save the completed string
#             RETURN
#
#         IF open_count < n THEN #we still have opening parentheses available
#             ADD "(" TO path
#             CALL backtrack(path, open_count + 1, close_count)
#             REMOVE last character FROM path #undo
#
#         IF close_count < open_count THEN #only close if there is an unmatched opening parenthesis
#             ADD ")" TO path
#             CALL backtrack(path, open_count, close_count + 1)
#             REMOVE last character FROM path #undo
#
#     CALL backtrack([], 0, 0)
#     RETURN results

#1st solution- Backtracking with open and close counts
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # Time: O(number of valid combinations * n), because each combination takes O(n), Space: O(n) recursion depth and path, not counting the output
        res = []  #stores all completed valid combinations

        def backtrack(path, open_count, close_count):
            if open_count == n and close_count == n:  #base case: used all n pairs
                res.append("".join(path))  #save a string copy; path will keep changing
                return

            if open_count < n:  #we can add an opening parenthesis if we have not used all n
                path.append("(")  #choose "("
                backtrack(path, open_count + 1, close_count)  #explore with one more open
                path.pop()  #undo the choice

            if close_count < open_count:  #only close if there is an unmatched opening parenthesis
                path.append(")")  #choose ")"
                backtrack(path, open_count, close_count + 1)  #explore with one more close
                path.pop()  #undo the choice

        backtrack([], 0, 0)  #start with an empty path and no parentheses used
        return res

# 1st Solution Logic:
# - Track how many "(" and ")" have been added.
# - Add "(" while open_count < n; add ")" only while close_count < open_count.
# - When both counts reach n, join the path and save the completed string.
# - After each recursive call, pop the last character to undo that choice.
# Tracing n = 2: start "". Add "(" -> "(". Add "(" -> "((". Add ")" -> "(()". Add ")" -> "(())", save it. Backtrack and try the other valid branch: "()" -> add "(" -> "()(" -> add ")" -> "()()", save it. Result: ["(())", "()()"].

#- Time: O(C_n * n), where C_n is the nth Catalan number. There are C_n valid strings, and joining each one costs O(n).
#- Space: O(n) auxiliary space for the recursion stack and current path, not counting the output.

# Interview follow ups on the 1st solution:
# Q: Why must close_count stay below open_count?
# A: A closing parenthesis is valid only when there is an unmatched opening parenthesis to close.




# ####################################################################################################
# FILE: BFS_and_DFS_1.py
# ####################################################################################################

from collections import deque, defaultdict
from typing import List, Optional

# ======================================================================================================
# TABLE OF CONTENTS
# ======================================================================================================
# PART 1: CONCEPTS + TEMPLATES
#   A. BFS vs DFS cheat sheet
#   B. Graph helper (get_neighbors)
#   C. Templates: Recursive DFS Tree / Recursive DFS Graph / Iterative DFS Tree / Iterative DFS Graph /
#                 BFS Tree / BFS Graph
# PART 2: PROBLEMS (each one: restate, clarifying questions, strategy, edge cases, pseudocode, solutions)
#   1. Maximum Depth of Binary Tree (LC 104) - DFS Tree (recursive + iterative)
#   2. Number of Provinces (LC 547)          - DFS Graph (recursive + iterative)
#   3. Number of Islands (LC 200)            - DFS Graph on a grid (recursive + iterative)
#   4. Maximum Width of Binary Tree (LC 662) - BFS Tree
#   5. Evaluate Division (LC 399)            - BFS Graph
#   6. Accounts Merge (LC 721)               - DFS + Graph (and Union Find)


# ======================================================================================================
# PART 1: CONCEPTS + TEMPLATES
# ======================================================================================================

# ------------------------------------------------------------------------------------------------------
# A. BFS vs DFS cheat sheet
# ------------------------------------------------------------------------------------------------------

# With graphs, you either traverse them using DFS or BFS.

# BFS = FIFO: First In, First Out.
# popleft() = Removes the first (leftmost) node.
# append() = Adds a node to the end (right side).
# Level by level: BFS explores the tree from top to bottom, one level at a time.
# Use BFS for: Finding a target, exploring levels/depths, or finding the closest node (fewest edges away).

# BFS for Graphs Syntax
# Allows for cycles, loops, multiple connections between nodes.
# To prevent redundant work like visiting the same node twice or an infinite loop, BFS must track visited nodes.

# Start with root node and visited set.
# While queue isn't empty. Loop through current node's neighbors.
# If neighbor is visited, skip it (continue).
# Otherwise, mark as visited and add to queue.

# BFS graphs
# Use when working with grids, adjacency lists, or networks.
# Structure can contain cycles or duplicate paths.
# Find shortest num of steps or min loops.
# Explore possible states (games, logic problems).

# Useful when all edges or nodes have the same cost because it will find the shortest path first.

# DF TREE VS GRAPH: trees have a built-in structure (left and right children), while graphs have connections (neighbors) that can form cycles.
# Needs visited to prevent revisiting nodes and getting stuck in cycles.
# Explores all connected neighbors.
# Trees are acyclical so we don't need to worry whether the same node has been visited, vs graphs where we must keep track of marking the node.

# DFS usually T: O(E + V), number of edges and nodes. For a grid of cells that are connected it's n^2 worst case, Space: O(N^2).

# Template checklist:
# 1. Recursive DFS Tree
# 2. Recursive DFS Graph
# 3. Iterative DFS Tree (stack)
# 4. Iterative DFS Graph (stack)
# 5. Iterative BFS Tree
# 6. Iterative BFS Graph


# ------------------------------------------------------------------------------------------------------
# B. Graph helper
# ------------------------------------------------------------------------------------------------------

def get_neighbors(graph, node):  # helper function
    return graph[node]  # Return all neighbors connected to the current node.
    # usually a dictionary, so it looks up the node in the dictionary and returns its associated value (the neighbors)


# ------------------------------------------------------------------------------------------------------
# C. Templates
# ------------------------------------------------------------------------------------------------------

# ---- 1. Recursive DFS Tree Template ----
def dfs(root):
    if root is None:
        return

    # Process current node.

    dfs(root.left)  # Explore left subtree.
    dfs(root.right)  # Explore right subtree.


# ---- 1b. Recursive DFS Tree with a target ----
def dfs(root, target):
    if root == None:
        return None

    if root.val == target:
        return root

    left = dfs(root.left, target)
    # Calls DFS recursively on the left child to search for the target.

    if left is not None:
        return left

    return dfs(root.right, target)
    # Calls DFS recursively on the right child.


# ---- 1c. Recursive DFS Tree Template that returns a value (e.g. LC 104) ----
def dfs(root):
    if root is None:
        return 0

    dfs(root.left)
    dfs(root.right)


# ---- 2. Recursive DFS Graph Template ----
def dfs_graph(graph, node, visited):
    if node in visited:  # if node already visited, stop exploring the graph
        return

    visited.add(node)  # mark current node as visited

    for neighbor in graph[node]:  # for each neighbor in the graph - check all the neighbors
        if neighbor not in visited:  # if the neighbor has not been visited
            dfs_graph(graph, neighbor, visited)  # explore recursively


# ---- 3. Iterative DFS Tree Template (Non-Recursive) ----
# Instead of recursion use a stack, implement preorder traversal DFS with a stack, because it's easiest
# (Current (Root)) -> visit all the Left until it can't -> then the Right -> redoes process of left then right)
# First process root node, then goes as left as possible, then goes to the right child and starts over,
# so keeps going leftwards until it can't....
def dfs_tree(root):
    stack = [root]  # Start with root in the stack.

    while stack:
        node = stack.pop()  # Pop the most recently added node, and stores it in node

        # Process current node.

        if node.left:  # checks whether the current node has a left child
            stack.append(node.left)  # if it does, add the left child to the stack

        if node.right:  # checks if current node has a right child
            stack.append(node.right)  # if it does, add the right child to the stack

# NOTE: a stack is LIFO, so with the order above the RIGHT child is popped first. To get a true preorder
# (left first) append the right child BEFORE the left child. Order doesn't matter for problems like max depth.


# ---- 4. Iterative DFS Graph Template ----
class Solution:
    def dfs_graph(self, graph, root, visited):

        stack = [root]  # Start with the starting node.
        visited.add(root)  # Mark it as visited.

        while stack:  # While stack is not empty.
            node = stack.pop()  # Remove the most recently added node store it as node

            for neighbor in graph[node]:  # Check all neighbors
                if neighbor in visited:  # if already visited
                    continue  # Skip the node and keep going
                visited.add(neighbor)  # Mark neighbor as visited
                stack.append(neighbor)  # Append/add neighbor to the stack


# ---- 5. BFS Tree Template ----
# https://www.youtube.com/watch?v=2aA0JfkOCD4
from collections import deque
def bfs_trees(root):
    if not root:  # If tree contains no root, return None.
        return None

    queue = deque([root])  # Create a deque (queue) and start with the root.

    while len(queue) > 0:  # While the queue is not empty (nodes still exist).
        node = queue.popleft()  # Pop its left child, storing what is returned into node

        # Do what problem asks to the current node (e.g., check its value, add to result, etc.).

        for child in node.children:  # For any child amongst the node's children.
            queue.append(child)  # Append each child to the queue.

    return  # Return the result (depending on the problem).


# ---- 6. BFS Graphs Template ----
from collections import deque
def bfs_graphs(graph, root):

    queue = deque([root])  # Create a deque (queue) and add the starting node.
    visited = set([root])  # Create a set to track visited nodes, starting with root.

    while len(queue) > 0:  # Keep looping while the queue isn't empty.
        node = queue.popleft()  # Remove and return the first node from the queue.

        # Problem-specific logic (e.g., check target, update result, track values).

        for neighbor in graph[node]:  # Loop through all neighbors connected to the current node.
            if neighbor in visited:  # Check if the neighbor has already been visited.
                continue  # Skip this neighbor and move to the next one.

            visited.add(neighbor)  # Mark the neighbor as visited to prevent revisiting.
            queue.append(neighbor)  # Add the neighbor to the back of the queue.

    return visited  # Return all nodes visited during BFS.


# ======================================================================================================
# PART 2: PROBLEMS
# ======================================================================================================


# ======================================================================================================
# 1. Maximum Depth of Binary Tree (LC 104) - DFS Tree
# ======================================================================================================

# 1. Restate the problem
# "So we're given the root of a binary tree, and we need to find the longest path from the root down to a leaf node.
# Along the path we're counting the number of nodes as the depth, so a single node has depth 1."

# 2. Clarifying questions
# Could the tree be a long skewed chain (like 10^4+ nodes in a line)? (Recursion depth would equal the tree height, and Python's default limit is around 1000, so I'd go iterative with a stack to be safe.)
# Is the tree guaranteed to be a valid tree, no cycles or shared children? (Yes, so no visited set is needed.)
# Could I count levels with BFS instead? (Yes, the depth is just the number of levels, same complexity.)

# 3. Strategy/method, trade offs
# Pattern: DFS on a tree, break it into subproblems (max depth of the left subtree and of the right subtree).
# - Alternatives I considered: BFS counting levels, O(N) time and the queue holds up to a whole level.
# - I'm going with recursive DFS because it's the shortest and mirrors the definition of depth: 1 + max(left, right).
# - Trade off: O(N) worst case stack space because of the call stack, so on a very deep tree I'd switch to the iterative stack version.
# Count the root as 1, return max of left and right subtrees plus 1, so break it into subproblems, search max step of left subtree and right.
# ex 1: count our root node as 1, search the left subtree recursively, call max depth, we return 1 (1 level), search our right subtree recursively,
# call max depth, return is 2 (2 levels), go back up to the root and from the perspective of the root, we return 1 + max of left and right,
# max is 2, so we return 3 (1+2)

# 4. Edge cases
# Empty tree (root is None) -> depth 0.
# Single node -> depth 1.
# Skewed tree (every node has only one child) -> depth equals the number of nodes, worst case for the recursion stack.

# PSEUDOCODE
# FUNCTION maxDepth(root):
#     IF root is None: RETURN 0  # an empty tree has depth 0
#     left = maxDepth(root.left)  # depth of the left subtree
#     right = maxDepth(root.right)  # depth of the right subtree
#     RETURN 1 + max(left, right)  # count the current node on top of the deeper side

# 1st Solution - Recursive DFS
# T: O(N), S: O(N) worst case because we go through the entire tree!
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0  # If no root node exists, depth is 0.

        left = self.maxDepth(root.left)  # Find depth of left subtree recursively (looks at max depth of the root's left child).
        right = self.maxDepth(root.right)  # Find depth of right subtree recursively (looks at max depth of the root's right child).

        return 1 + max(left, right)  # Add current node to the greater depth (max subtree's depth of both of the subtrees)

# 1st Solution Logic:
# Your original DFS Tree template + these additions:
# 1. return 0 -> base case for an empty node.
# 2. left = dfs(root.left) -> save left subtree result.
# 3. right = dfs(root.right) -> save right subtree result.
# 4. return 1 + max(left, right) -> return the greater depth + current node.
# New Syntax: max(a, b) returns the greater value of the two; 1 + counts the first node; left variable that's stored left subtree, right variable that's stored right subtree

# - Time: O(N)  every node is visited once.
# - Space: O(N) worst case (skewed tree), O(log N) for a balanced tree, it's the call stack.

# 1st Solution Follow ups:
# Q: What if the tree is too deep for recursion?
# A: Use the iterative DFS with a stack that stores each node with its depth. That's the 2nd solution.

# 2nd Solution - Iterative DFS (stack), preorder traversal
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        if root is None:  # if no root node exists, then we return 0, exit the function
            return 0

        stack = [[root, 1]]  # Create a stack that stores current node and the depth of each node. Root, its depth is 1
        result = 1  # tracks our maximum depth, we know it's at least 1 because we stored the root, we can later update it

        while stack:  # While stack is not empty
            node, depth = stack.pop()  # Pop 2 values (the most recently added node, and its depth)
            if node:  # If node exists
                result = max(result, depth)  # update our result with the maximum between the previous node's depth and the current node's depth
                stack.append([node.left, depth + 1])  # add left children to the stack and increment the depth
                stack.append([node.right, depth + 1])  # add right children to the stack and increment the depth
        # Keep traversing the tree until the stack is empty
        return result

# 2nd Solution Logic:
# Stack stores the current node and its depth.
# Pop the most recently added node and retrieve the node and its depth.
#   updating our result throughout
# Push (append) current node's left and right children onto the stack with depth + 1.
# Continue until the stack is empty, then return the maximum depth.
# Trees are acyclical so we don't need to worry whether the same node has been visited vs for graphs, we must keep track of marking the node

# - Time: O(N)  every node is pushed and popped once.
# - Space: O(N) worst case, the stack.

# 2nd Solution Follow ups:
# Q: Why no visited set here?
# A: A tree has no cycles, every node has exactly one parent, so we can never reach the same node twice.


# ======================================================================================================
# 2. Number of Provinces (LC 547) - DFS Graph
# ======================================================================================================

# 1. Restate the problem
# "So we're given an n x n matrix where isConnected[i][j] is 1 if city i and city j are directly connected and 0 if not.
# Connections are transitive, a -> b, b -> c means a -> c indirectly, and a group of connected cities is called a province.
# We need to return the total number of provinces."
# Vocab: group of connected cities is called a province.
# "isConnected[i][j] is 1 or 0" means it's an adjacency matrix which shows whether each pair of nodes is connected, 1 if connected, 0 if not.
# Goal: return the total num of provinces, so looking for the number of connected components.

# 2. Clarifying questions
# Is the matrix always symmetric, with 1s on the diagonal? (Yes, isConnected[i][j] == isConnected[j][i] and every city is connected to itself, so I don't need special handling for self loops.)
# Could n be big enough for recursion to be a problem? (n is at most 200, so recursion is fine, but the iterative version is the safer fallback.)
# Do I need to return which cities are in each province? (No, only the count, so I don't need to store the components.)

# 3. Strategy/method, trade offs
# Pattern: Graph connected components with DFS, the "count the groups" signal.
# - Alternatives I considered: BFS (same idea with a queue), or Union Find where the answer is the number of distinct roots.
# - I'm going with DFS over the adjacency matrix because the matrix is already the graph, no need to build an adjacency list.
# - Trade off: scanning a row of the matrix to find neighbors costs O(n) per node, so O(n^2) total, which is optimal since we have to read the matrix anyway.
# Strategy: Use DFS to find all connected components (provinces).
# Core idea: Keep track of visited nodes using a set and maintain a running count of provinces.
# Loop through each node: if already visited, skip it because it belongs to a connected component (province) we already explored.
# If not, increment our province count (BEFORE starting DFS)
# And start DFS to visit all connected nodes, updating visited.
# Continue our loop until connected components all visited, and return the count
#
# For example, we have these connected components rep our provinces:
# 1-2, 3-4-5, 6
# start at node 1 and explore that component (2) with DFS
# there are no more unvisited nodes, increment province count by 1, then start the loop over, skipping 2.
#
# start at node 3 and explore nodes 3, 4, and 5.
# Once DFS finishes, increment our province count by 1.
# Go back to the loop: it skips nodes 4 and 5 because they're already visited.
# If we reach node 6 and it hasn't been visited, start another DFS
#
# Check all nodes connected to 6, then increment our count by 1.
# All nodes have been checked, return connected component count: 3

# 4. Edge cases
# No connections except the diagonal -> every city is its own province, answer is n.
# Everything connected -> answer is 1.
# n = 1 -> answer is 1.
# Indirect connection only (a-b, b-c, but isConnected[a][c] = 0) -> still the same province.

# PSEUDOCODE
# FUNCTION findCircleNum(isConnected):
#     visited = empty set, count = 0
#     FUNCTION dfs(i):
#         mark i visited
#         FOR each j in 0..n-1:
#             IF j not visited AND isConnected[i][j] == 1: dfs(j)
#     FOR each i in 0..n-1:
#         IF i not visited:
#             dfs(i)  # explore the whole province
#             count += 1  # one more province
#     RETURN count

# 1st Solution - Recursive DFS
# Recursive: first write everything skipping the helper, then after count and before the for loop add the helper function (at the top)
# T: O(n^2), S: O(n)  (visited set + recursion stack)
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:

        n = len(isConnected)  # Get number of nodes
        visited = set()  # Keep track of visited nodes
        count_of_provinces = 0

        # DFS helper function
        def dfs(i):
            visited.add(i)  # BASE CASE (stopping condition): when we visit a node, add it to visited set, prevents us from revisiting the same node and being stuck in a loop
            for j in range(n):  # Go through neighbors and check which nodes are connected.
                if j not in visited and isConnected[i][j] == 1:
                    dfs(j)  # Recursive call: explore connected node j

        for i in range(n):  # Go through every node (0 to n-1)
            if i not in visited:
                dfs(i)
                count_of_provinces += 1

        return count_of_provinces

# 1st Solution Logic:
# Loop through every node, skipping the ones already visited since they belong to a province we counted.
# On an unvisited node, DFS marks the entire connected component as visited, then we add 1 to the count.
# Number of times we start a fresh DFS = number of provinces.

# - Time: O(n^2)  each node scans its whole row of the matrix.
# - Space: O(n)  the visited set and the recursion stack.

# 1st Solution Follow ups:
# Q: Why increment the count before/around the DFS and not inside it?
# A: One DFS call from an unvisited node explores a whole province, so counting once per fresh start is exactly one per province.

# 2nd Solution - Iterative DFS (stack)
# Instead of recursively calling DFS on each connected, unvisited node, we add it to the stack.
# We keep popping (removing) nodes and pushing (adding) their unvisited neighbors until the stack is empty.
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)  # Get number of nodes.
        visited = set()  # Keep track of visited nodes.
        count_of_provinces = 0

        for i in range(n):  # Go through every node (0 to n-1).
            if i not in visited:
                stack = [i]  # Start stack with the current node.
                visited.add(i)

                while stack:  # While stack is not empty.
                    node = stack.pop()  # Remove most recently added node.

                    for j in range(n):  # Check every possible neighbor.
                        if j not in visited and isConnected[node][j] == 1:
                            visited.add(j)  # Mark neighbor as visited.
                            stack.append(j)  # Add neighbor to stack.

                count_of_provinces += 1  # Finished exploring one province.

        return count_of_provinces

# 2nd Solution Logic:
# Same idea as the recursive version, but the stack replaces the recursion.
# Mark a node visited when it's pushed (not when popped) so it can never be pushed twice.
# When the stack empties, one whole province is explored, so increment the count.

# - Time: O(n^2)
# - Space: O(n)  the visited set and the stack.

# 2nd Solution Follow ups:
# Q: Why recursive vs iterative?
# A: Same complexity, iterative avoids the recursion limit on deep graphs.


# ======================================================================================================
# 3. Number of Islands (LC 200) - DFS Graph (Grid)
# ======================================================================================================

# 1. Restate the problem
# "So we're given an m x n grid of '1's (land) and '0's (water), and we need to count the islands, where an island is land
# connected horizontally or vertically (not diagonally) and surrounded by water."
# It's an adjacency matrix (2D grid of rows and columns): "1" = land, "0" = water.

# 2. Clarifying questions
# Are the grid values strings ("1") or integers (1)? (Strings on LeetCode, so comparing to the integer 1 would never match.)
# Am I allowed to modify the input grid? (If yes I could sink visited land by setting it to "0" and drop the visited set. I'm keeping a visited set so I don't mutate the input.)
# How big can the grid get, could recursion blow the stack? (Up to 300 x 300, so one giant island is 90,000 cells deep, which exceeds Python's recursion limit, so the iterative version is the safer one.)

# 3. Strategy/method, trade offs
# Pattern: Graph connected components with DFS on a grid, each cell is a node and its 4 neighbors are its edges.
# - Alternatives I considered: BFS (same idea with a queue), or Union Find over the land cells.
# - I'm going with DFS because it's the shortest to write and each cell is visited once.
# - Trade off: O(m*n) extra space for the visited set (could be O(1) by sinking land in place), and recursion depth can reach m*n on one huge island.
# Higher-level big idea:
# - Find an unvisited "1" -> increment island count.
# - DFS explores all connected "1"s in all 4 directions (up, down, left, right), marking them visited (4 direction check)
# If it finds an unvisited "1", it recursively moves to that cell and repeats the same check
# - Stop when there are no more connected land cells
# Keep scanning for another unvisited "1", ignoring the water "0"s -> count the "1" as a new island, and repeats recursion
# - Return the total number of islands.

# 4. Edge cases
# Empty grid or all water -> 0 islands.
# All land -> 1 island.
# Single row or single column -> bounds check must handle m = 1 or n = 1.
# Diagonal land cells (like "1" at (0,0) and (1,1)) -> two separate islands, diagonals don't connect.
# Non-square grid -> rows and columns must be measured separately (m = len(grid), n = len(grid[0])).

# PSEUDOCODE
# FUNCTION numIslands(grid):
#     m = rows, n = columns, visited = empty set, count = 0
#     FUNCTION dfs(r, c):
#         mark (r, c) visited
#         FOR each of the 4 directions:
#             (nr, nc) = neighbor
#             IF in bounds AND grid[nr][nc] == "1" AND not visited: dfs(nr, nc)
#     FOR each cell (r, c):
#         IF grid[r][c] == "1" AND not visited:
#             dfs(r, c)  # explore the entire island
#             count += 1  # one more island
#     RETURN count

# 1st Solution - Recursive DFS
# T: O(m*n), S: O(m*n)
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m = len(grid)  # Get number of rows
        n = len(grid[0])  # get number of columns
        visited = set()  # Keep track of visited nodes.
        count_of_islands = 0

        # DFS helper function
        def dfs(r, c):  # Explore connected land starting from the current cell's coordinates (row and column).
            visited.add((r, c))  # Mark current cell as visited.

            directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # Define the four directions we can move: right, left, down, up.

            for off_r, off_c in directions:  # Find the four neighboring cells (coordinates) around our current cell.
                nr = r + off_r  # Calculate the neighbor's row coordinate by adding the row offset.
                nc = c + off_c  # Calculate the neighbor's column coordinate by adding the column offset.

                # Some if checks to see if the neighbor is valid, land, and unvisited.
                if (0 <= nr < m and 0 <= nc < n  # Check if the neighbor's row and column are within the grid boundaries.
                    and grid[nr][nc] == "1"  # Check if it's land.
                    and (nr, nc) not in visited):  # Check if it hasn't been visited.
                    dfs(nr, nc)  # If it passes all those checks, recursively explore the next connected neighbor.

        # Go through every cell in the grid (all the rows and columns) if the current cell is land and hasn't been visited
        # start DFS to explore its connected land cells, then increment the island count by 1.
        for r in range(m):
            for c in range(n):
                if grid[r][c] == "1" and (r, c) not in visited:
                    dfs(r, c)
                    count_of_islands += 1

        return count_of_islands  # return the count

# 1st Solution Logic:
# Keep track of visited cells and the running count of islands.
# Define a recursive DFS helper function to explore connected land cells
# Define the four directions to check around the current cell (right, left, down, up).
# Inner for loop: goes through each direction to get the row and column offsets for the neighboring cell
# If statement checks if the neighboring cell is within the grid, is land ("1"), and hasn't been visited.
# If valid, recursively call DFS to explore the connected neighbor until there are no more
# Outer for loops scan the entire grid for unvisited "1" cells.
# When an unvisited "1" is found, start DFS to explore its entire island.
# Once DFS finishes exploring that island, increment the island count by 1.
# Continue scanning the grid for more unvisited "1" cells.
# Return the total number of islands.

# - Time: O(m*n)  every cell is visited once, with 4 constant neighbor checks.
# - Space: O(m*n)  the visited set and the recursion stack in the worst case.

# 1st Solution Follow ups:
# Q: How can I use O(1) extra space for visited?
# A: Overwrite each visited land cell with "0" (sink it) so it can't be found again. That mutates the input, so only if allowed.

# 2nd Solution - Iterative DFS (stack)
# DF Iteratively: With a stack (instead of recursive call) and visited set (because graph, trees not)
# Find an unvisited "1" (land) cell, ignoring the "0" water cells, and make visited set, make a stack to explore all
# connected neighboring cells horizontally and vertically) until the stack is empty, that would mean
# one complete island has been explored and visited, and we'd increment the island count
# and we'd restart the process and search for the next unvisited "1" (land) cell
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m = len(grid)  # Get number of rows
        n = len(grid[0])  # get number of columns
        visited = set()  # Keep track of visited nodes.
        count_of_islands = 0

        # Go through every cell in the grid (all the rows and columns) if the current cell is land and hasn't been visited
        for r in range(m):  # outer loop scans entire grid
            for c in range(n):
                if grid[r][c] == "1" and (r, c) not in visited:  # checks for if the current cell is land and hasn't been visited
                    stack = [(r, c)]  # Start a stack with current land cell's coordinates (#rows, #columns)
                    visited.add((r, c))  # Mark current cell as visited.

                    while stack:  # while stack is not empty
                        cr, cc = stack.pop()  # remove the most recently added cell to explore it
                        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # here are the 4 directions we can move
                        # same row move 1 right, one left, 1 row down/up, same column

                        # Find the 4 neighbor cells (coordinates of):
                        for off_r, off_c in directions:  # go through each of the four directions, getting the row offset (off_r) and column offset (off_c) for each one.
                            nr = cr + off_r  # get the neighbor's row coordinate by adding the row offset to current cell's row
                            nc = cc + off_c  # get the neighbor's column coordinate by adding the column offset to current cell's column

                            # Some if checks to see if the neighboring cell is within the grid, is land, and hasn't been visited.
                            if (0 <= nr < m and 0 <= nc < n  # Check if the neighbor's row and column are within the grid boundaries.
                                and grid[nr][nc] == "1"  # Check if it's land.
                                and (nr, nc) not in visited):  # Check if it hasn't been visited.

                                # Add valid neighbors: Mark the neighbor as visited and add its coordinates to the stack.
                                visited.add((nr, nc))
                                stack.append((nr, nc))

                    count_of_islands += 1  # increment the count after the stack is empty to add a new island; continue scanning the grid.

        return count_of_islands  # return the count

# 2nd Solution Logic:
# Keep track of visited nodes and running count of islands
# Enter outer for loop: scanning the entire grid, find an unvisited "1" (new island)
# if statement confirms it's land and unvisited
# Initialize stack: Add its coordinates and mark it visited (so our stack stores connected 1 cells that need to be explored)
# Inner while loop: Pop cells from the stack and check their four neighbors until the stack is empty.
# Find the neighbors of the current cell, in 4 directions (adding the offset to original row or column, to get new coordinates of the neighbor cell)
# Check if the neighbor is valid (within the grid coordinates), land, and unvisited
# Mark the neighbor as visited and add its coordinates to the stack.
# once the stack is empty, one complete island has been explored, increment the count.
# outer for loop resumes, continue scanning for unvisited "1"s
# Return the total number of islands at the end

# - Time: O(m*n)
# - Space: O(m*n)  the visited set, and the stack holds at most the cells of one island.

# 2nd Solution Follow ups:
# Q: Why iterative over recursive here?
# A: A single large island makes the recursion as deep as the island, which can hit Python's recursion limit. The stack lives on the heap so it doesn't.


# ======================================================================================================
# 4. Maximum Width of Binary Tree (LC 662) - BFS Tree
# ======================================================================================================

# 1. Restate the problem
# "So we're given a binary tree, and the width of a level is the distance between its leftmost and rightmost non-null nodes,
# counting the null positions in between. We need to return the maximum width across all levels."
# Big idea: looking at distance between the leftmost non-null node and rightmost non-null node
# counting null / missing nodes positions between the two
# including the rightmost and leftmost nodes in our calculation? yes.

# 2. Clarifying questions
# Can the tree be deep and sparse enough for the position indexes to overflow? (In Python integers are unbounded so no, but in Java or C++ I'd subtract the level's first index from every position to keep the numbers small. The answer is guaranteed to fit in a 32-bit int.)
# Do null nodes in the middle of a level count toward the width? (Yes, that's the whole trick, which is why I give every node a position index instead of just counting nodes.)
# Does a level with a single node have width 1? (Yes.)

# 3. Strategy/method, trade offs
# Pattern: BFS on a tree, level by level, with a position index like a heap (left child = 2*pos, right child = 2*pos + 1).
# - Alternatives I considered: DFS storing the first position seen at each depth, then width = pos - first[depth] + 1. Same O(N).
# - I'm going with BFS because the width is naturally a per-level quantity, so it's easy to read the first and last positions of the queue.
# - Trade off: O(W) space for the queue where W is the widest level of actual nodes, and the position indexes can grow huge in a skewed tree in other languages.
# Strategy:
# Use BFS to explore the tree level by level and find the widest level,

# 4. Edge cases
# Empty tree -> 0.
# Single node -> 1.
# A level with only one node whose sibling subtree is missing -> width 1, null positions only count BETWEEN two real nodes.
# Skewed tree -> every level has width 1, but the position indexes double each level.
# Gaps in the middle of a level -> they count toward the width.

# PSEUDOCODE
# if root is empty: return 0
# queue = [(root, 1)] #Initialize queue with (root, position)
# best = 0  # set best_max_depth = 0

# while queue: # while queue's not empty:
#     l = leftmost non null node position
#     r = rightmost non null node position
#     width = r - l + 1
#     best = max(best, width)

#     for each node in current level: # Process each node at the current level:
#         pop (node, pos) #Remove the first (node, position) pair from the queue.
#         if left child: append (left, pos * 2)
#         if right child: append (right, pos * 2 + 1)

# return best

# Solution - BFS with position indexes
# T: O(N), S: O(N) worst case (the widest level)
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        if root is None:
            return 0  # If tree is empty, return 0.

        queue = deque([(root, 1)])  # Create a deque (queue) and start with the root and its position index (node, position)
        best = 0  # Keep track of the maximum width.

        while len(queue) > 0:  # While the queue is not empty (nodes still exist).
            nodes_in_level = len(queue)  # Get the number of nodes at the current level.
            best = max(best, queue[-1][1] - queue[0][1] + 1)  # Find larger width between the best so far and current level's width
            # To get the current width, we subtract from the last node's position the first node's position and add 1 so we don't leave out the starting (first) positions.
            for i in range(nodes_in_level):  # Process each node at the current level.
                node, pos = queue.popleft()  # Pop from left side, storing the node and its position index.

                if node.left:  # If the current node has a left child.
                    queue.append((node.left, pos * 2))  # Add the left child with its position index.

                if node.right:  # If the current node has a right child.
                    queue.append((node.right, pos * 2 + 1))  # Add the right child with its position index.

        return best  # Return the maximum width of the binary tree.

# Solution Logic:
# 1. Start the queue with the root and its position index.
# 2. Get the number of actual nodes at the current level.
# 3. Calculate the level's width using the first and last nodes' position indexes, including gaps.
# 4. Update best with the largest width found so far.
# 5. Remove each node and add its existing children with their position indexes.
# 6. Repeat for every level and return best
#
# Extra notes:
#   Since our queue stores: (node, position)
#   queue[-1][1]  # Get the SECOND item in the last tuple
#   queue[0][1]  # Get the SECOND item in first tuple
#   Subtraction gives you the distance; adding 1 includes the starting (first) position.

# - Time: O(N)  every node is added and removed once.
# - Space: O(N)  the queue holds up to the widest level.

# Solution Follow ups:
# Q: Why 2*pos and 2*pos + 1?
# A: It numbers the nodes like a complete binary tree (a heap), so a missing node still "reserves" its position and gaps show up in the subtraction.
# Q: Could the positions overflow in another language?
# A: Yes on a deep sparse tree. Subtract the first position of the level from every position in that level so the numbers stay small.


# ======================================================================================================
# 5. Evaluate Division (LC 399) - BFS Graph
# ======================================================================================================

# 1. Restate the problem
# "So we're given equations like a / b = value, and a list of queries like c / d, and for each query we need to return the
# answer using the equations, or -1.0 if it can't be determined."
# Given a list of equations [a,b], [b,c], etc
# - [a, b] represents a/b, where a is the numerator and b is the denominator.

# 2. Clarifying questions
# Can a query use a variable that never appears in any equation? (Yes, and then the answer is -1.0, even for x / x with an unknown x.)
# Can the equations contradict each other or divide by zero? (No, all values are positive and the input is guaranteed to have no contradictions, so any path between two variables gives the same product.)
# What about a query like a / a where a does appear in the equations? (The answer is 1.0, our BFS gets that for free since root == target on the first pop.)
# Are the number of queries large compared to the number of variables? (Not very large, so a fresh BFS per query is fine. If it were huge I'd precompute with Union Find with weights.)

# 3. Strategy/method, trade offs
# Pattern: Graph path search with BFS, the "chain relationships and multiply along a path" signal.
# - Alternatives I considered: DFS for the path (same complexity), Floyd-Warshall to precompute every pair O(V^3), or weighted Union Find.
# - I'm going with an adjacency list + BFS per query because it's simple and each query is just a path search.
# - Trade off: each query costs O(V + E), so many queries are slower than precomputing, but the graph is small.
# 1. How does it work from the example:
# - To find a/c, multiply a/b x b/c. The middle variable (b) cancels out, leaving a/c.
# - This leads to the intuition in the code: map every variable to all the variables it can be divided by.
# 2. We know that we should turn the equations into a graph
# - How: build an adjacency list where each variable (node) points to its connected neighbors along with the edge weight.
# 3. Account for reverse directions
# - Forward (a -> b): Use the original equation value # since a/b = value from our word problem
# - Backward (b -> a): Use value's reciprocal (1/value) so the math stays correct.

# 4. Edge cases
# Either variable missing from the graph -> -1.0.
# Same variable on both sides and present in the graph -> 1.0.
# Both variables exist but in different components (no path between them) -> -1.0.
# Long chain a/b, b/c, c/d with query a/d -> multiply all three along the path.

# PSEUDOCODE
# FUNCTION calcEquation(equations, values, queries):
#     graph = map of variable -> list of (neighbor, weight)
#     FOR each equation (a, b) with value v:
#         graph[a].append((b, v))  # a / b = v
#         graph[b].append((a, 1 / v))  # b / a = 1 / v
#     FUNCTION bfs(root, target):
#         IF root or target not in graph: RETURN -1
#         queue = [(root, 1)], visited = {root}
#         WHILE queue:
#             node, weight = queue.popleft()
#             IF node == target: RETURN weight  # product of the edges along the path
#             FOR each (neighbor, w) of node:
#                 IF neighbor not visited:
#                     mark visited, queue.append((neighbor, weight * w))
#         RETURN -1  # no path
#     RETURN [bfs(a, b) for each query (a, b)]

# Solution - Build the graph, then BFS per query
# T: Number of queries * (size of graph: V + E), S: V + E size of graph
# deque lets us efficiently remove items from the front of the BFS queue; defaultdict(list) automatically creates an empty list for each new variable in the graph.
from collections import deque, defaultdict
from typing import List, Optional
class Solution:
    def calcEquation(self, equations, values, queries):

        graph = defaultdict(list)  # build graph (adj list) using defaultdict(list) where map a to a list of pairs (b (denom), a/b (eq))
        # automatically creates an empty list for each new variable in the graph.
        # here we're creating an adjacency list where each node maps to a list of its connected nodes and the result of dividing by each one
        for i, (a, b) in enumerate(equations):  # Go through each equation and get its matching index in values.
            graph[a].append((b, values[i]))  # Build directed edge, store b as a neighbor of a, and the equation a/b which is values at index i
            graph[b].append((a, 1 / values[i]))  # Same thing in opposite direction, take inverse of the equation

        # Run bfs, a/b a->b root is a, find a path starting from a getting to b and multiply the weight of the edges and return that
        def bfs_graphs(graph, root, target):

            if root not in graph or target not in graph:
                return -1  # Return -1 if either root or target does not appear in the graph (adjacency list we made)

            queue = deque([(root, 1)])  # Start with the root node and a running product of 1
            visited = set([root])  # Track nodes we already visited.

            while len(queue) > 0:
                node, weight = queue.popleft()  # Get the next node and the edge weight (product of the nodes multiplied) calculated to reach it.
                if node == target:  # if we get to a point where node is equal to target, we return the weight
                    return weight
                for neighbor, wei in graph[node]:  # Go through every neighbor and pair (neighbor, weight aka b, a/b)
                    if neighbor in visited:  # Skip neighbors we have already visited.
                        continue
                    visited.add(neighbor)  # Mark the node as visited.
                    queue.append((neighbor, weight * wei))  # Multiply the current product by the new weight result and add the neighbor to the queue.

            return -1  # Return -1 if there is no path from the source to the target.

        return [bfs_graphs(graph, q[0], q[1]) for q in queries]  # Run BFS from each query's first variable to its second variable and collect the results.

# Solution Logic:
# 1. Build the Graph (Adjacency List)
#    - Loop through each equation (a / b = val).
#    - Add a forward edge: a -> b with weight val (representing a / b).
#    - Add a backward edge: b -> a with weight 1 / val (representing b / a).
#
# 2. Initialize BFS Queue & Tracking
#    - Check if the start and target variables exist in the graph (return -1 if not).
#    - Set up a queue holding tuples of (current_node, current_weight). Start with the root node and a weight of 1.
#    - Set up a visited set to track nodes you've already explored.
#
# 3. Traverse & Accumulate Products
#    - Pop the front node and its running weight from the queue.
#    - Check: If this node is your target, you're done, return the product!
#    - For each unvisited neighbor, push (neighbor, weight * edge_weight) into the queue and mark it as visited so intermediate variables cancel out along the path.

# - Time: O(Q * (V + E))  one BFS per query over the whole graph in the worst case.
# - Space: O(V + E)  the adjacency list, plus the queue and visited set per query.

# Solution Follow ups:
# Q: Why is any path fine, not just the shortest one?
# A: The input is consistent, so every path between two variables multiplies to the same value. BFS just finds one quickly.
# Q: What if there are a huge number of queries?
# A: Precompute with weighted Union Find (each variable stores its ratio to its root) so each query is nearly O(1), or run Floyd-Warshall once on a small graph.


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



# ####################################################################################################
# FILE: Binary_Search_1.py
# ####################################################################################################

#BINARY SEARCH - Solutions
#Time complexity template: every loop iteration throws away HALF of the remaining search space, so it's O(log n). TIME COMPLEXITY LOGARITHMIC.
#Everything below is built from my two templates, so I'm pasting them here as the reference.
#
#TEMPLATE 1: Classic binary search (find an exact target)
   def binary_search(arr: list, target: int):
       left, right = 0, len(arr) - 1  # initialize left and right pointers at the ends of the array
       while left <= right:  # while they haven't crossed (= includes the case where they point at the same element)
           mid = (left + right) // 2  # find the middle index
           if arr[mid] == target:  # check if the middle element is the target
               return mid  # we found our target!
           elif arr[mid] < target:  # middle element is smaller than target
               left = mid + 1  # search the right half -> shift left to 1 past mid
           else:  # middle element is larger than target
               right = mid - 1  # search the left half -> shift right to 1 prior to mid
       return -1  # target is not in the array!
#
#TEMPLATE 2: Binary search on a monotonic condition (First True binary search)
   The condition only changes in ONE direction, like [False, False, False, True, True, True].
   We're looking for the FIRST True, not just any True, so when we find one we keep searching earlier.
   def binary_search(arr, target):
       left, right = 0, len(arr) - 1
       first_true_index = -1  # best candidate so far; -1 means no True was found
       while left <= right:
           mid = (left + right) // 2
           if feasible(mid):  # does mid satisfy the condition (True or False)
               first_true_index = mid  # store it as the best candidate so far
               right = mid - 1  # keep exploring earlier indexes to find the FIRST True
           else:
               left = mid + 1  # not feasible, search the right half
       return first_true_index  # first True index, or -1 if no valid candidate was found

#Layout for every problem: restate -> clarifying questions -> strategy -> edge cases -> (pseudocode if complex) ->
#1st solution -> logic recap -> time/space -> interview follow ups -> then the alternate solutions the same way.



# ======================================================================================================
#1. Search Insert Position (LC 35)
# ======================================================================================================

#1. Restate the problem
#"So we're given a sorted array of distinct integers and a target, and we need to return the index where the target is,
# or the index where it would be inserted to keep the array sorted."

#2. Clarifying questions
#Does the array support O(1) random access, like a normal array? (Binary search needs it, a linked list would force a linear scan.)
#Will I be inserting into this array repeatedly after finding the position? (Inserting into a plain array shifts elements and costs O(n), so I'd suggest a different structure.)
#Could the numbers be large enough that (left + right) overflows a 32-bit int in a language like Java or C++? (Python won't overflow, but I'd write left + (right - left) // 2 there.)

#3. Strategy/method, trade offs
#Pattern: First True binary search (find the first index where nums[i] >= target).
#Why it fits: The sorted array creates a monotonic condition, so I can find the insertion position by eliminating half the search space each time.
#- Alternatives: Classic binary search or linear scan, which is O(n).
#- I'm going with First True because it directly finds the correct insertion position in O(log n).
#- Trade off: Requires a sorted array and random access. O(1) extra space.

#4. Edge cases
#Target smaller than every element -> answer is 0.
#Target bigger than every element -> answer is len(nums), no feasible index was found.
#Target sits between two elements -> answer is the index of the bigger neighbor.
#Exact match -> return that index (that's why the condition is >= and not >).
#Single element array -> only two possible answers, 0 or 1.

#1st solution- First True Template (first index where nums[i] >= target)
from typing import List
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1  #pointers at both ends, the search space starts as the whole array
        first_true_index = -1  #best candidate so far: the first index where nums[mid] >= target. -1 means we haven't found one yet

        def feasible(mid):  #the monotonic condition, it goes False ... False True ... True across the sorted array
            return nums[mid] >= target  #True once we've reached a value that's at least the target

        while left <= right:  #keep going while the search space isn't empty
            mid = (left + right) // 2  #middle index of the current search space
            if feasible(mid):  #nums[mid] is big enough to be the insertion spot
                first_true_index = mid  #store it as the best candidate so far
                right = mid - 1  #an EARLIER index might also work, so keep exploring the left half
            else:
                left = mid + 1  #nums[mid] is too small, the answer has to be to its right

        return first_true_index if first_true_index != -1 else len(nums)  #nothing was >= target, so it belongs after the last element

# 1st Solution Logic:
# - Start by checking the middle index to see whether nums[mid] >= target, since the array is sorted and this condition changes from False to True only once.
# - If the middle value is big enough, save its index as a possible insertion spot and move right to mid - 1, because an earlier value might also be big enough.
# - If the middle value is too small, move left to mid + 1 because the insertion spot must be farther right.
# - Keep narrowing the search until the pointers cross. If a candidate was saved, it is the first value >= target; otherwise every value is smaller, so return len(nums).
# Tracing [1,3,5,6], target 5: mid=1 -> 3>=5 False, left=2. mid=2 -> 5>=5 True, store 2, right=1. Loop ends -> return 2.
# Tracing [1,3,5,6], target 7: nothing is ever True, first_true_index stays -1 -> return len(nums) = 4.

#- Time: O(log n)  Every iteration cuts the search space in half, so we do about log2(n) iterations.
#- Space: O(1)  We only keep a few integer variables, no extra structures.

# Interview follow ups on the 1st solution:
#
# Q: Why >= and not > in the condition?
# A: With >= an exact match counts as True, so I return the target's own index. With > I'd skip past an existing target and return the index AFTER it, which is wrong for this problem.
#
# Q: Why return len(nums) when first_true_index is -1?
# A: -1 only means "no element was >= target", so the target is bigger than everything and belongs at the very end, index len(nums).
#
#2nd Solution- Classic Template (return left after the loop)
from typing import List
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1  #same pointers as the classic template
        while left <= right:
            mid = (left + right) // 2  #middle index
            if nums[mid] == target:  #found the target exactly, its index is the answer
                return mid
            elif nums[mid] < target:  #middle is too small, the answer is to the right
                left = mid + 1
            else:  #middle is too big, the answer is to the left
                right = mid - 1
        return left  #target wasn't found. left has crossed right, and left is the spot where the target would be inserted

# 2nd Solution Logic:
# - Start with left and right covering the whole sorted array, then check the middle value against the target.
# - If nums[mid] is smaller, move left to mid + 1; if it's bigger, move right to mid - 1. If it equals the target, return its index.
# - If the target isn't found, the pointers eventually cross. At that point, every value before left is smaller than the target and every value from left onward is bigger.
# - So left is exactly the index where the target belongs, and I return it instead of -1.
# Tracing [1,3,5,6], target 2: mid=1 -> 3>2, right=0. mid=0 -> 1<2, left=1. Loop ends (left=1 > right=0) -> return 1.

#- Time: O(log n)  Same halving as before, we discard half the array every iteration.
#- Space: O(1)  Just the three index variables.

# Interview follow ups on the 2nd solution:
#
# Q: Why is returning left correct, and not right?
# A: When the loop ends, right is the index of the last element smaller than the target, and left = right + 1 is the position right after it, which is where the target belongs. Returning right would be one slot too early.
#
# Q: Which version do you prefer?
# A: The First True version, because the same template also solves problems like finding the first bad version or the first position in a sorted array. This classic version is shorter for this exact problem.

#3rd Solution- Linear Scan (baseline)
from typing import List
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        # Time: O(n), Space: O(1)
        for i, num in enumerate(nums):  #check every element from the left
            if num >= target:  #first value that's at least the target is the answer
                return i
        return len(nums)  #every value was smaller, so it goes at the end

# 3rd Solution Logic:
# - Start at the first element and check each value against the target.
# - As soon as a value is >= target, return its index because that's the first position where the target can go.
# - If I finish checking the array without finding one, every value is smaller, so return len(nums).
# - This checks the same condition as the binary-search solution, but one element at a time instead of cutting the search range in half.

#- Time: O(n)  In the worst case the target belongs at the end, so we look at every element.
#- Space: O(1)  No extra memory.

# Interview follow ups on the 3rd solution:
#
# Q: Is there a built in for this?
# A: Yes, bisect.bisect_left(nums, target) returns exactly this index, in O(log n).
from typing import List
import bisect
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        return bisect.bisect_left(nums, target)  #bisect_left returns the leftmost index where target can be inserted keeping the list sorted


# ======================================================================================================
#2. Binary Search (LC 704)
# ======================================================================================================

#1. Restate the problem
#"So we're given a sorted array of unique integers and a target, and we need to return the index of the target, or -1 if it isn't there."

#2. Clarifying questions
#Does the array support O(1) random access? (If it's a linked list or an expensive remote read, the whole idea of jumping to the middle breaks.)
#Will I search the SAME array for many targets? (Then I could build a hash map once for O(1) lookups, but if it's already sorted binary search needs no extra memory.)
#Is the array's size known? (If it's unbounded or hidden behind a reader, I first have to find an upper bound by doubling.)

#3. Strategy/method, trade offs
#Pattern: Classic binary search (compare the middle element with the target and eliminate half the search space).
#Why it fits: The array is sorted, so each comparison tells me which half I can eliminate.
#- Alternatives: Linear scan, O(n), or a hash set, which requires O(n) extra space.
#- I'm going with binary search because it gives O(log n) search time without extra memory.
#- Trade off: Requires sorted data and random access. It returns any matching index, not necessarily the first if duplicates exist.

#4. Edge cases
#Target not in the array -> loop ends with left > right, return -1.
#Single element array -> mid is that element, found or not found in one step.
#Target is the first or the last element -> still found, because left and right include both ends (left <= right).
#Target smaller or larger than everything -> pointers cross without a match, return -1.

#1st solution- Classic Template
from typing import List
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1  #initialize left and right pointers at the ends of the array

        while left <= right:  #while they haven't crossed. The = matters, when left == right there's still one element to check
            mid = (left + right) // 2  #find the middle index
            if nums[mid] == target:  #the middle element is the target
                return mid  #we found it, return its INDEX
            elif nums[mid] < target:  #middle is smaller than the target
                left = mid + 1  #search the right half, shift left to one past mid (mid itself was already checked)
            else:  #middle is larger than the target
                right = mid - 1  #search the left half, shift right to one before mid

        return -1  #pointers crossed, so the target isn't in the array

# 1st Solution Logic:
# - Start with left and right at the ends of the array so the whole array is the current search window.
# - Check the middle element. If it equals the target, return its index immediately.
# - If the middle value is smaller than the target, everything at or before mid is too small, so move left to mid + 1.
# - If the middle value is bigger, everything at or after mid is too big, so move right to mid - 1.
# - Repeat on the remaining half. If left passes right, the search window is empty and the target isn't present, so return -1.
# Tracing [-1,0,3,5,9,12], target 9: mid=2 -> 3<9, left=3. mid=4 -> 9==9 -> return 4.
# Tracing the same array, target 2: mid=2 -> 3>2, right=1. mid=0 -> -1<2, left=1. mid=1 -> 0<2, left=2. left>right -> return -1.

#- Time: O(log n)  We discard half of the remaining elements on every iteration, so there are at most about log2(n) iterations.
#- Space: O(1)  Only three integer variables are used, no matter how big the array is.

# Interview follow ups on the 1st solution:
#
# Q: Why left <= right and not left < right?
# A: When left == right there's still exactly one element in the window that hasn't been checked. With < I'd stop too early and could miss the target when it's the last remaining element.
#
# Q: Why mid + 1 and mid - 1 instead of just mid?
# A: I already checked mid and it wasn't the target, so I can exclude it. Using plain mid could keep the window the same size and loop forever.
#
#2nd Solution- First True Template (first index where nums[mid] >= target)
from typing import List
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1
        first_true_index = -1  #first index whose value is >= target

        def feasible(mid):
            return nums[mid] >= target  #False for values smaller than target, True from the target onwards

        while left <= right:
            mid = (left + right) // 2
            if feasible(mid):
                first_true_index = mid  #candidate, but an earlier one might also be True
                right = mid - 1  #keep searching earlier
            else:
                left = mid + 1

        if first_true_index != -1 and nums[first_true_index] == target:  #the first value >= target must actually EQUAL the target
            return first_true_index
        return -1  #either nothing was >= target, or the first one that was is bigger than the target

# 2nd Solution Logic:
# - Start by checking the middle value against target using the condition nums[mid] >= target. Because nums is sorted, this condition is False for smaller values and True from the first value that's big enough onward.
# - When the condition is True, save mid and keep searching to the left, since an earlier index might also qualify.
# - When it's False, move right because every value at or before mid is too small.
# - Once the search ends, check whether the saved index actually equals target. If it does, return that first occurrence; if not, the target isn't in the array.

#- Time: O(log n)  Same halving as the classic template.
#- Space: O(1)  A few integer variables only.

# Interview follow ups on the 2nd solution:
#
# Q: Why would I use this instead of the classic version?
# A: When there can be duplicates and I need the FIRST occurrence, because this version keeps searching left even after it sees a candidate. The classic version stops at whichever copy it lands on.

#3rd Solution- Recursive
from typing import List
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Time: O(log n), Space: O(log n) for the call stack
        def helper(left, right):  #searches nums[left..right]
            if left > right:  #base case: the window is empty, the target isn't there
                return -1
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return helper(mid + 1, right)  #recurse into the right half
            else:
                return helper(left, mid - 1)  #recurse into the left half
        return helper(0, len(nums) - 1)  #start with the whole array

# 3rd Solution Logic:
# - Begin by calling helper with the full range, from index 0 through the last index.
# - Each call checks the middle value. If it matches target, return that index.
# - If the middle value is smaller, call helper again on the right half; if it's larger, call helper on the left half.
# - Keep repeating until a match is found or left > right, which means the range is empty and the helper returns -1.
# - Each call cuts the remaining range roughly in half, so the recursion has about log2(n) levels.

#- Time: O(log n)  One recursive call per halving, so about log2(n) calls.
#- Space: O(log n)  Each call stays on the call stack until the recursion unwinds, and the depth is about log2(n).

# Interview follow ups on the 3rd solution:
#
# Q: Why is iterative better than recursive here?
# A: The iterative version uses O(1) space instead of O(log n) stack space, and there's no risk of hitting the recursion limit. It also matches the template, so there's less to get wrong.


# ======================================================================================================
#3. Koko Eating Bananas (LC 875)
# ======================================================================================================

#1. Restate the problem
#"So we're given piles of bananas and h hours, and we need to find the minimum eating speed k, in bananas per hour, so that Koko
# finishes every pile within h hours, where each hour she eats from only one pile."

#2. Clarifying questions
#Will I be asked this for many different h values on the same piles? (Then the feasibility check is reused and I could pre-sort the piles to speed it up.)
#Could the total number of hours overflow a 32-bit int? (Piles of 10^9 at speed 1 over many piles can, which matters in Java or C++, so I'd use a 64-bit sum.)
#Is it okay that I never modify the piles array, and just read it to compute hours? (Yes, binary search here is over the speeds, not over the array.)

#3. Strategy/method, trade offs
#Pattern: Binary search on the answer + First True (find the minimum feasible eating speed).
#Why it fits: Once an eating speed works, every faster speed also works, creating a monotonic condition.
#- Alternatives: Try every speed from 1 to max(piles), which takes O(n * m), where m = max(piles).
#- I'm going with binary search because feasibility is monotonic, giving O(n log m).
#- Trade off: Requires a monotonic feasibility condition and an O(n) check for each candidate speed.

#4. Edge cases
#h equals the number of piles -> she needs one hour per pile, so the answer is max(piles).
#Single pile -> answer is ceil(pile / h).
#Huge h -> answer is 1, speed 1 already fits.
#A pile that ends early still costs the full hour, which is why we round UP (ceil) per pile and don't add up total bananas.

#PSEUDOCODE
# FUNCTION minEatingSpeed(piles, h):
#     left = 1, right = max(piles)                  # speeds to search
#     first_true_index = -1
#     FUNCTION feasible(speed):
#         hours = sum of ceil(pile / speed) for each pile
#         RETURN hours <= h                           # True means she can finish in time
#     WHILE left <= right:
#         mid = (left + right) // 2
#         IF feasible(mid): first_true_index = mid, right = mid - 1   # works, try a slower speed
#         ELSE: left = mid + 1                                        # too slow, need faster
#     RETURN first_true_index

#1st solution- First True Template on the Speed
from typing import List
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Time: O(n log m), Space: O(1) where m = max(piles)
        left, right = 1, max(piles)  #slowest sensible speed is 1, and the fastest we'd ever need is the biggest pile (one hour per pile)
        first_true_index = -1  #smallest speed that works so far

        def feasible(speed):  #can Koko finish all piles within h hours at this speed?
            hours = 0  #total hours needed at this speed
            for pile in piles:
                hours += (pile + speed - 1) // speed  #ceiling division with integers: a pile that finishes early still costs the whole hour
                if hours > h:  #already over the limit, no need to keep adding
                    return False
            return hours <= h  #monotonic: a faster speed never takes MORE hours, so this goes False...False True...True

        while left <= right:  #while there are still speeds to try
            mid = (left + right) // 2  #candidate speed
            if feasible(mid):  #she finishes in time at this speed
                first_true_index = mid  #store it as the best answer so far
                right = mid - 1  #but a slower speed might work too, so search the lower half
            else:
                left = mid + 1  #too slow, she needs to eat faster

        return first_true_index  #always found, because speed max(piles) always works (h >= number of piles)

# 1st Solution Logic:
# - Set the possible eating speeds from 1 through max(piles), since speed 1 is the slowest option and max(piles) is fast enough to finish each pile in one hour.
# - For each middle speed, calculate the hours needed by adding ceil(pile / speed) for every pile. If the total is <= h, that speed is fast enough.
# - If the speed works, save it and search lower speeds because a slower speed might also finish on time.
# - If it doesn't work, search higher speeds because Koko needs to eat faster.
# - Continue until the search range is empty. The smallest saved speed is the minimum speed that works.
# Tracing [3,6,7,11], h=8: speeds 1..11. mid=6 -> hours 1+1+2+2=6 <= 8 True, store 6, right=5. mid=3 -> 1+2+3+4=10 > 8 False, left=4. mid=4 -> 1+2+2+3=8 True, store 4, right=3. Loop ends -> return 4.

#- Time: O(n log m)  We binary search over m = max(piles) possible speeds, which is log m iterations, and each check scans all n piles.
#- Space: O(1)  We only keep a few integers, the piles array is never copied or modified.

# Interview follow ups on the 1st solution:
#
# Q: Why is binary search valid here, how do you know the condition is monotonic?
# A: If Koko can finish at speed k, then at any faster speed every pile takes the same or fewer hours, so she can still finish. So feasibility only flips once, from False to True, as speed grows.
#
# Q: Why is the upper bound max(piles)?
# A: At speed max(piles) every pile takes exactly one hour, and no faster speed can do better than one hour per pile. So anything above max(piles) is never needed.
#
#2nd Solution- Same Template with a Tighter Lower Bound
from typing import List
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Time: O(n log m), Space: O(1)
        left = max(1, -(-sum(piles) // h))  #-(-a // b) is ceiling division. At speed k she needs at least total/k hours, so k >= ceil(total / h)
        right = max(piles)  #same upper bound as before
        first_true_index = -1

        def feasible(speed):
            return sum((pile + speed - 1) // speed for pile in piles) <= h  #total hours at this speed must fit in h

        while left <= right:
            mid = (left + right) // 2
            if feasible(mid):
                first_true_index = mid
                right = mid - 1
            else:
                left = mid + 1
        return first_true_index

# 2nd Solution Logic:
# - First calculate a lower bound for the speed: even if Koko used every minute efficiently, she needs at least total_bananas / speed hours.
# - Rearranging that gives speed >= ceil(total_bananas / h), so any smaller speed is guaranteed to fail.
# - Start the search at that lower bound instead of 1, then calculate the hours for each middle speed just as before.
# - When a speed works, save it and search slower; when it fails, search faster. The first working speed is still the minimum answer, but the search skips speeds that cannot work.

#- Time: O(n log m)  Same bound as before, the smaller range only reduces the number of iterations a bit.
#- Space: O(1)  Still only a few integer variables.

# Interview follow ups on the 2nd solution:
#
# Q: Does the tighter bound change the answer?
# A: No. Every speed it skips is guaranteed infeasible, so the first True speed is the same one the 1st solution finds.

#3rd Solution- Try Every Speed (brute force baseline)
from typing import List
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Time: O(n * m), Space: O(1)
        for speed in range(1, max(piles) + 1):  #try speeds from slowest to fastest
            hours = sum((pile + speed - 1) // speed for pile in piles)  #total hours at this speed
            if hours <= h:  #the first speed that fits is the minimum one
                return speed

# 3rd Solution Logic:
# - Start with speed 1 and calculate how many hours Koko would need to finish all the piles.
# - If the total is within h, return that speed because all smaller speeds have already been checked and failed.
# - Otherwise, increase the speed by 1 and calculate the hours again.
# - This finds the minimum speed, but it can be very slow because it may test every speed up to max(piles).

#- Time: O(n * m)  Up to m speeds, and each one scans all n piles.
#- Space: O(1)  No extra structures.

# Interview follow ups on the 3rd solution:
#
# Q: How do you speed it up?
# A: The hours only go down as speed goes up, so the speeds I'm scanning are monotonic, and I can binary search them instead of trying each one. That's the 1st solution.


# ======================================================================================================
#4. Search in Rotated Sorted Array (LC 33)
# ======================================================================================================

#1. Restate the problem
#"So we're given a sorted array of distinct integers that was rotated at some unknown pivot, and we need to return the index of the target,
# or -1 if it isn't there, in O(log n) time."

#2. Clarifying questions
#Will I search many different targets in the same array? (Then I find the pivot once and every later search is a plain binary search.)
#Is the rotation point given or can I get it for free? (If I know the pivot, the problem collapses into a normal binary search on one half.)
#Does the array support O(1) random access? (Everything here depends on jumping straight to the middle.)

#3. Strategy/method, trade offs
#Pattern: Modified binary search (identify the sorted half and check whether the target falls within its range).
#Why it fits: At least one half is always sorted, so I can use its range to eliminate half the search space.
#- Alternatives: Linear scan, O(n), or find the rotation pivot first and then run a separate binary search.
#- I'm going with the one-pass approach because it searches in O(log n).
#- Trade off: More conditional logic than classic binary search, and this approach assumes distinct values.

#4. Edge cases
#Array not rotated at all -> the left half is always sorted, it behaves like a normal binary search.
#Single element -> either it's the target or it isn't.
#Target is the pivot (the minimum) -> found when mid lands on it, or when we move into the right half.
#nums[left] == nums[mid] (only when left == mid) -> that's why the sorted-left check uses <= and not <.

#PSEUDOCODE
# FUNCTION search(nums, target):
#     left = 0, right = len(nums) - 1
#     WHILE left <= right:
#         mid = (left + right) // 2
#         IF nums[mid] == target: RETURN mid
#         IF nums[left] <= nums[mid]:                       # the LEFT half [left..mid] is sorted
#             IF nums[left] <= target < nums[mid]: right = mid - 1    # target is inside the sorted left half
#             ELSE: left = mid + 1                                    # otherwise it must be in the right half
#         ELSE:                                              # the RIGHT half [mid..right] is sorted
#             IF nums[mid] < target <= nums[right]: left = mid + 1    # target is inside the sorted right half
#             ELSE: right = mid - 1                                   # otherwise it must be in the left half
#     RETURN -1

#1st solution- Classic Template + Check Which Half Is Sorted
from typing import List
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1  #pointers at both ends, same as the classic template

        while left <= right:  #while the window isn't empty
            mid = (left + right) // 2  #middle index
            if nums[mid] == target:  #the middle is the target
                return mid

            if nums[left] <= nums[mid]:  #the left half [left..mid] has no rotation break in it, so it's sorted (<= covers left == mid)
                if nums[left] <= target < nums[mid]:  #target fits inside the sorted left half's range
                    right = mid - 1  #so it can only be in the left half, discard the right
                else:
                    left = mid + 1  #target is outside that range, it must be in the right half
            else:  #otherwise the right half [mid..right] must be the sorted one
                if nums[mid] < target <= nums[right]:  #target fits inside the sorted right half's range
                    left = mid + 1  #so it can only be in the right half, discard the left
                else:
                    right = mid - 1  #target is outside that range, it must be in the left half

        return -1  #pointers crossed, the target isn't in the array

# 1st Solution Logic:
# - Start with the full array and check the middle value. If it equals target, return its index.
# - Otherwise, determine which half is sorted: if nums[left] <= nums[mid], the left half is sorted; if not, the right half is sorted.
# - Check whether target falls within the sorted half's value range.
# - If it does, move the pointers to keep that half. If it doesn't, discard that half and search the other one.
# - Repeat until the target is found or the pointers cross, meaning the target isn't present.
# Tracing [4,5,6,7,0,1,2], target 0: mid=3 (7). left half [4..7] is sorted but 0 isn't in [4,7) -> left=4. mid=5 (1): nums[4]=0 <= 1, left half [0,1] sorted, 0 in [0,1) -> right=4. mid=4 -> found 0 -> return 4.

#- Time: O(log n)  Every iteration discards half of the window, even though the array is rotated.
#- Space: O(1)  Only the three index variables.

# Interview follow ups on the 1st solution:
#
# Q: How do you know one half is always sorted?
# A: The array has only ONE rotation break point where a big value is followed by a small one. When I cut at mid, the break can only be in one of the two halves, so the other half has no break and is fully sorted.
#
# Q: Why nums[left] <= nums[mid] and not <?
# A: When left == mid (a window of one or two elements), nums[left] equals nums[mid], and the left "half" is just that one element, which is sorted. Using < would treat it as the unsorted side and go the wrong way.
#
#2nd Solution- Find the Pivot (First True), Then Classic Binary Search
from typing import List
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Time: O(log n), Space: O(1)
        n = len(nums)
        left, right = 0, n - 1
        pivot = -1  #first_true_index: the index of the smallest element (where the rotation happened)

        def feasible(mid):  #True for everything from the pivot onward, False for the big values before it
            return nums[mid] <= nums[-1]  #in the right part every value is <= the last element, in the left part every value is bigger than it

        while left <= right:  #First True template to find the pivot
            mid = (left + right) // 2
            if feasible(mid):
                pivot = mid  #candidate pivot
                right = mid - 1  #keep looking earlier for the first True
            else:
                left = mid + 1

        if nums[pivot] <= target <= nums[-1]:  #target belongs to the right sorted part [pivot..n-1]
            left, right = pivot, n - 1
        else:  #otherwise it can only be in the left sorted part [0..pivot-1] (empty if the array isn't rotated)
            left, right = 0, pivot - 1

        while left <= right:  #now it's just the classic template on one sorted piece
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

# 2nd Solution Logic:
# - First locate the rotation point by finding the index of the smallest value. The condition nums[mid] <= nums[-1] is False in the left sorted section and True from the rotation point onward.
# - When the middle value satisfies that condition, save its index and keep searching left for an earlier one. Otherwise, move right.
# - Once the pivot is found, use nums[pivot] and nums[-1] to decide which of the two sorted sections could contain target.
# - Set left and right to that section, then compare the middle value with target and narrow the range until the target is found or the pointers cross.
# Tracing [4,5,6,7,0,1,2], target 0: pivot = 4 (value 0). 0 is in [0, 2] -> search [4..6] -> found at 4.

#- Time: O(log n)  Two binary searches in a row, each O(log n), which is still O(log n) overall.
#- Space: O(1)  Just index variables.

# Interview follow ups on the 2nd solution:
#
# Q: Why compare with nums[-1] and not nums[0] to find the pivot?
# A: The last element is always part of the right sorted piece, so "<= nums[-1]" cleanly separates the two pieces, including the not-rotated case where every element is True. Comparing with nums[0] breaks when the array isn't rotated.
#
# Q: Which solution would you use in an interview?
# A: The one pass version (1st) is shorter and does it in a single binary search. The two step version is easier to reason about, and it's better if I need the pivot for multiple searches.


# ======================================================================================================
#5. Single Element in a Sorted Array (LC 540)
# ======================================================================================================

#1. Restate the problem
#"So we're given a sorted array where every element appears exactly twice except one that appears once, and we need to find that single element
# in O(log n) time and O(1) space."

#2. Clarifying questions
#Can I trust the input is valid (odd length, every other value exactly twice), or should I defend against bad input? (The alignment trick below relies on the guarantee.)
#Is the array too large to fit in memory, so that minimizing the number of reads matters? (Binary search only touches about log n elements.)
#Do I only need the value, or would the index also be useful? (They're related, so I can return either.)

#3. Strategy/method, trade offs
#Pattern: First True binary search on pair indexes (find the first broken pair).
#Why it fits: The single element shifts the pairing pattern, creating a condition I can use to eliminate half the search space.
#- Alternatives: XOR every element, which takes O(n) time, or use a hash map, which requires O(n) extra space.
#- I'm going with binary search because it finds the single element in O(log n).
#- Trade off: Relies on sorted, adjacent pairs and exactly one unpaired element.

#4. Edge cases
#Single element array -> that element is the answer.
#Single element is at the start, in the middle, or at the end -> all handled by the pair index range going up to n // 2.
#The last pair index (n // 2) points at the last element alone, so it's treated as True by default.

#PSEUDOCODE
# FUNCTION singleNonDuplicate(nums):
#     left = 0, right = len(nums) // 2          # search over PAIR indices, pair p starts at index 2*p
#     first_true_index = -1
#     FUNCTION feasible(p):
#         RETURN 2*p is the last index OR nums[2*p] != nums[2*p + 1]     # the pair at p is broken
#     WHILE left <= right:
#         mid = (left + right) // 2
#         IF feasible(mid): first_true_index = mid, right = mid - 1
#         ELSE: left = mid + 1
#     RETURN nums[2 * first_true_index]

#1st solution- First True Template on the Pair Index
from typing import List
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) // 2  #search over pair numbers: pair p starts at index 2*p. n is odd, so n // 2 is the last pair, which is just the last element on its own
        first_true_index = -1  #first pair that is broken

        def feasible(p):  #is the pair starting at index 2*p broken (or the last lone element)?
            i = 2 * p  #the index where this pair should start
            return i == len(nums) - 1 or nums[i] != nums[i + 1]  #reached the last index, or the two neighbors don't match

        while left <= right:
            mid = (left + right) // 2  #pair number
            if feasible(mid):  #the pair here is already broken, so the single element is at this pair or earlier
                first_true_index = mid  #candidate
                right = mid - 1  #keep checking earlier pairs
            else:  #the pair is intact, so everything before and including it is correctly aligned
                left = mid + 1  #the single element is to the right

        return nums[2 * first_true_index]  #the first broken pair starts exactly at the single element

# 1st Solution Logic:
# - Before the single number, matching pairs begin at even indexes: 0, 2, 4, and so on. For pair number p, compare nums[2*p] with nums[2*p + 1].
# - If they match, the pairs are still aligned and the single number must be farther right. If they differ, the single number is at this pair or earlier.
# - Check the middle pair number. When it is broken, save it and search earlier pairs; when it is intact, search later pairs.
# - The first broken pair starts at the single number, so return nums[2 * first_true_index]. The final pair index represents the lone last element, so the search always has a broken pair to find.
# Tracing [1,1,2,3,3,4,4,8,8]: pairs p=0..4. mid=2 -> nums[4]=3, nums[5]=4 differ -> True, store 2, right=1. mid=0 -> 1==1 False, left=1. mid=1 -> nums[2]=2, nums[3]=3 differ -> True, store 1, right=0. Loop ends -> nums[2] = 2.

#- Time: O(log n)  We binary search over about n / 2 pair indices, so about log2(n) iterations.
#- Space: O(1)  Only index variables.

# Interview follow ups on the 1st solution:
#
# Q: Why does the single element always sit on an even index?
# A: Everything before it is made of complete pairs, so it sits after an even number of elements, at an even index. That's also why the array length is always odd.
#
# Q: Why search pairs instead of every index?
# A: Pairs give me a clean monotonic condition. Looking at an arbitrary index I'd have to figure out whether I'm on the first or second element of a pair, which is where off by one bugs come from.
#
#2nd Solution- Index XOR 1 Trick (converging pointers)
from typing import List
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1  #this version squeezes the window until one element is left, so it uses left < right
        while left < right:  #stop when left == right, that's the single element
            mid = (left + right) // 2
            if nums[mid] == nums[mid ^ 1]:  #mid ^ 1 flips the last bit: for even mid it's mid + 1, for odd mid it's mid - 1, so it's mid's PARTNER if everything is aligned
                left = mid + 1  #the pair is intact, so the single element is to the right of mid
            else:
                right = mid  #the pair is broken, so the single element is at mid or to its left (mid could be it, so keep it)
        return nums[left]  #pointers met on the single element

# 2nd Solution Logic:
# - Keep a search window from left to right. For each middle index, use mid ^ 1 to find its expected partner: mid + 1 for an even index and mid - 1 for an odd index.
# - If nums[mid] matches its partner, the pair is intact and the single number must be to the right, so move left to mid + 1.
# - If they don't match, the single number is at mid or earlier, so move right to mid. Keep mid because it could itself be the answer.
# - Continue until left and right meet. That remaining index is the single number.
# Tracing [1,1,2,3,3,4,4,8,8]: mid=4 -> nums[4]=3 vs nums[5]=4 differ -> right=4. mid=2 -> 2 vs nums[3]=3 differ -> right=2. mid=1 -> 1 vs nums[0]=1 equal -> left=2. left == right -> nums[2] = 2.

#- Time: O(log n)  The window halves every iteration.
#- Space: O(1)  Just two pointers.

# Interview follow ups on the 2nd solution:
#
# Q: Why left < right and right = mid here, when the template uses <= and mid - 1?
# A: Here I'm not looking for a match to return, I'm squeezing the window down to the answer. mid can still be the answer, so I can't discard it with mid - 1, and I stop when one element is left.
#
# Q: Why is mid ^ 1 safe from going out of bounds?
# A: mid is always less than right, so mid <= n - 2. If mid is even, mid + 1 <= n - 1 is in range. If mid is odd, mid - 1 >= 0 is in range.

#3rd Solution- XOR Everything (ignores the sorted order)
from typing import List
class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        res = 0  #0 is the do nothing value for XOR
        for num in nums:
            res ^= num  #a number XOR itself is 0, so every pair cancels and only the single element survives
        return res

# 3rd Solution Logic:
# - Start with res = 0, then go through every number and XOR it into res.
# - Each repeated pair cancels out because a value XORed with itself becomes 0.
# - The one value without a pair is left in res, so return it.
# - This also works if the array isn't sorted, but it checks every element and therefore takes O(n) time.

#- Time: O(n)  We XOR every element once.
#- Space: O(1)  A single variable.

# Interview follow ups on the 3rd solution:
#
# Q: Why not just use this?
# A: The problem asks for O(log n), and this is O(n). It's a good correct baseline to mention, but it doesn't use the sorted property.


# ======================================================================================================
#6. Valid Perfect Square (LC 367)
# ======================================================================================================

#1. Restate the problem
#"So we're given a positive integer num, and we need to return True if it's a perfect square, meaning some integer times itself equals num,
# without using a built in square root function."

#2. Clarifying questions
#Do I only need True/False, or would the square root itself also be useful? (Binary search finds the root along the way.)
#Could num be large enough that mid * mid overflows in a fixed-width language? (Python won't overflow, but in Java or C++ I'd compare mid <= num // mid or use a 64-bit long.)
#Will I be asked this for many numbers? (Then precomputing the perfect squares up to the maximum once and using a set could be faster.)

#3. Strategy/method, trade offs
#Pattern: Binary search on the answer (search for an integer root whose square equals num).
#Why it fits: As the candidate root increases, its square also increases, so I can eliminate half the possible roots each time.
#- Alternatives: Try every possible root, O(n^0.5), or use Newton's method to approximate the square root.
#- I'm going with binary search because it gives O(log n) time.
#- Trade off: Requires integer comparisons and multiple iterations; Newton's method typically converges faster in practice.

#4. Edge cases
#num = 1 -> root is 1, so True.
#num = 2, 3 -> not perfect squares, the search ends without a match.
#Large perfect squares like 2147395600 -> found in about 31 steps.
#Root candidates never need to go above num, since for num >= 1 the root is at most num.

#1st solution- Classic Template over Candidate Roots
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # Time: O(log n), Space: O(1)
        left, right = 1, num  #candidate roots, the answer (if it exists) is somewhere in 1..num

        while left <= right:
            mid = (left + right) // 2  #candidate root
            square = mid * mid  #what that root squares to
            if square == num:  #found an integer whose square is exactly num
                return True
            elif square < num:  #the square is too small, so the root must be bigger
                left = mid + 1
            else:  #the square is too big, so the root must be smaller
                right = mid - 1

        return False  #no integer squares to num

# 1st Solution Logic:
# - Set the possible integer roots from 1 through num, then check the middle candidate.
# - Square mid and compare it with num. If they are equal, return True because an integer root exists.
# - If the square is smaller, the root must be larger, so move left to mid + 1. If it's larger, move right to mid - 1.
# - Keep narrowing the candidates. If the pointers cross without an exact match, no integer squares to num, so return False.
# Tracing num=16: mid=8 -> 64>16, right=7. mid=4 -> 16==16 -> True.
# Tracing num=14: mid=7 -> 49>14, right=6. mid=3 -> 9<14, left=4. mid=5 -> 25>14, right=4. mid=4 -> 16>14, right=3. left>right -> False.

#- Time: O(log n)  The range of candidates is halved each iteration.
#- Space: O(1)  Only a few integers.

# Interview follow ups on the 1st solution:
#
# Q: Can mid * mid overflow?
# A: Not in Python. In Java or C++ with 32-bit ints it can, so I'd either use a long, or compare mid <= num // mid (division instead of multiplication), so nothing ever exceeds num.
#
# Q: Can you shrink the upper bound?
# A: Yes. For num >= 4 the root is at most num // 2, so I can start right at num // 2 (and handle 1 separately). It doesn't change the big O but it saves a couple of iterations.
#
#2nd Solution- First True Template (first root whose square is >= num)
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # Time: O(log n), Space: O(1)
        left, right = 1, num
        first_true_index = -1  #smallest root whose square is at least num

        def feasible(x):
            return x * x >= num  #False for small roots, True once the square reaches num

        while left <= right:
            mid = (left + right) // 2
            if feasible(mid):
                first_true_index = mid  #candidate
                right = mid - 1  #look for a smaller root
            else:
                left = mid + 1

        return first_true_index * first_true_index == num  #the first root that reaches num must hit it exactly, otherwise num skipped over it

# 2nd Solution Logic:
# - Treat each possible root x as a candidate and check whether x * x >= num. As x increases, this condition changes from False to True.
# - When the middle candidate satisfies it, save that index and search left for a smaller candidate that also reaches num.
# - When it doesn't, move right because a larger root is needed.
# - The first candidate whose square reaches num is the smallest such root. Check whether its square equals num exactly; if it does return True, otherwise num is not a perfect square.

#- Time: O(log n)  Binary search over the candidate roots.
#- Space: O(1)  Only a few integers.

# Interview follow ups on the 2nd solution:
#
# Q: Why is first_true_index never -1 here?
# A: The right bound is num, and num * num >= num is always true for num >= 1, so at least one candidate satisfies the condition.

#3rd Solution- Newton's Method
class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        # Time: O(log n), Space: O(1)
        x = num  #start from a guess that's definitely >= the root
        while x * x > num:  #keep improving while the guess is too big
            x = (x + num // x) // 2  #average the guess with num / guess, the new guess is always closer to the true root
        return x * x == num  #the loop stops at the integer root of num (rounded down), check whether it's exact

# 3rd Solution Logic:
# - Start with x = num as an initial estimate of the square root.
# - Repeatedly replace x with the average of x and num // x. This brings the estimate closer to the square root very quickly.
# - Stop when the next estimate would no longer be smaller than the current one. The current x is then the integer square root, the largest integer whose square is <= num.
# - Check x * x == num: if they are equal, num is a perfect square; otherwise it isn't.
# Tracing num=16: x=16 -> (16+1)//2=8 -> (8+2)//2=5 -> (5+3)//2=4, 4*4=16 not > 16, stop, 16==16 True.

#- Time: O(log n)  The error roughly squares smaller each step, so it takes very few iterations, comfortably within O(log n).
#- Space: O(1)  One variable.

# Interview follow ups on the 3rd solution:
#
# Q: Why does the loop stop on x * x <= num?
# A: Starting above the root and always moving down, the first time x * x is no longer greater than num, x is exactly the integer root of num (rounded down). Integer division makes sure it never undershoots below that.
#
# Q: Why is this faster than binary search?
# A: Newton's method roughly doubles the number of correct digits every step, while binary search gains one bit per step. For interview constraints both are fine, binary search is simpler to get right.


# ======================================================================================================
#7. Find First and Last Position of Element in Sorted Array (LC 34)
# ======================================================================================================

#1. Restate the problem
#"So we're given a sorted array that may contain duplicates and a target, and we need to return the first and last index where the target appears,
# or [-1, -1] if it isn't there, in O(log n) time."

#2. Clarifying questions
#Do I need the actual positions, or would the COUNT of occurrences be enough? (The count is just last - first + 1, so it would come out of the same two searches.)
#Will I be asked this for many targets on the same array? (Each query is still O(log n), so there's nothing extra to precompute.)
#Is random access cheap? (Both searches jump straight to the middle.)

#3. Strategy/method, trade offs
#Pattern: First True binary search twice (find the first index >= target and the first index > target).
#Why it fits: The sorted array lets me independently find the target's left and right boundaries.
#- Alternatives: Find any occurrence with binary search and expand outward, which can take O(n) in the worst case.
#- I'm going with two boundary searches because each finds one edge in O(log n), keeping the overall time O(log n).
#- Trade off: Requires two binary search passes instead of one, but still uses O(1) extra space.

#4. Edge cases
#Target not in the array -> the first value >= target isn't the target (or there isn't one), return [-1, -1].
#Empty array -> first_true returns -1, return [-1, -1].
#Target appears once -> start and end are the same index.
#Target is the whole array -> start = 0 and "first index greater than target" doesn't exist, so end = len(nums) - 1.

#PSEUDOCODE
# FUNCTION searchRange(nums, target):
#     FUNCTION first_true(check):            # the First True template, check(i) is the monotonic condition
#         left = 0, right = len(nums) - 1, first_true_index = -1
#         WHILE left <= right:
#             mid = (left + right) // 2
#             IF check(mid): first_true_index = mid, right = mid - 1
#             ELSE: left = mid + 1
#         RETURN first_true_index
#     start = first_true(nums[i] >= target)
#     IF start == -1 OR nums[start] != target: RETURN [-1, -1]    # the target isn't there
#     after = first_true(nums[i] > target)                          # first value strictly bigger than target
#     end = len(nums) - 1 IF after == -1 ELSE after - 1             # last target sits right before it
#     RETURN [start, end]

#1st solution- First True Template Twice
from typing import List
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # Time: O(log n), Space: O(1)
        def first_true(check):  #my First True template, returns the first index where check(i) is True, or -1 if there is none
            left, right = 0, len(nums) - 1
            first_true_index = -1
            while left <= right:
                mid = (left + right) // 2
                if check(mid):
                    first_true_index = mid  #candidate, an earlier one might also be True
                    right = mid - 1
                else:
                    left = mid + 1
            return first_true_index

        start = first_true(lambda i: nums[i] >= target)  #first index whose value is at least the target
        if start == -1 or nums[start] != target:  #nothing is >= target, or the first value that is isn't actually the target
            return [-1, -1]

        after = first_true(lambda i: nums[i] > target)  #first index whose value is strictly bigger than the target
        end = len(nums) - 1 if after == -1 else after - 1  #the last target is right before it, or the array's last index if nothing is bigger
        return [start, end]

# 1st Solution Logic:
# - First search for the left edge by checking nums[mid] >= target. If the condition is True, save mid and keep searching left; if it's False, move right.
# - Check whether the saved index actually contains target. If not, the target isn't present, so return [-1, -1].
# - Then search for the first value greater than target by using nums[mid] > target. Save qualifying indexes and keep searching left in the same way.
# - That index is one position after the target's last copy, so subtract 1 to get the right edge. If no greater value exists, use the final array index.
# Tracing [5,7,7,8,8,10], target 8: first index >= 8 is 3. First index > 8 is 5. So the answer is [3, 5 - 1] = [3, 4].

#- Time: O(log n)  Two binary searches, each halving the search space, so 2 * log n which is still O(log n).
#- Space: O(1)  A few integers, and the helper doesn't build any new structures.

# Interview follow ups on the 1st solution:
#
# Q: Why not do one binary search and then walk left and right?
# A: If the whole array is the target, walking takes O(n), which breaks the O(log n) requirement. Two binary searches stay logarithmic in every case.
#
# Q: Why two different conditions, >= and >?
# A: >= finds the first copy of the target (the boundary before it), and > finds the first value after the last copy (the boundary after it). The last copy is one index before that second boundary.
#
#2nd Solution- Classic Template, Keep Going After a Match
from typing import List
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # Time: O(log n), Space: O(1)
        def find_bound(find_first):  #runs the classic template once, either hunting the left edge or the right edge
            left, right = 0, len(nums) - 1
            bound = -1  #best matching index found so far
            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:  #a match, but there could be more copies on one side
                    bound = mid  #remember it
                    if find_first:
                        right = mid - 1  #looking for the FIRST copy, so keep searching to the left
                    else:
                        left = mid + 1  #looking for the LAST copy, so keep searching to the right
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1
            return bound

        return [find_bound(True), find_bound(False)]  #left edge and right edge, each -1 if the target isn't there

# 2nd Solution Logic:
# - Run a search across the array, checking the middle value against target.
# - If the middle value is smaller or larger, move the corresponding pointer to keep only the half where the target could be.
# - When the middle equals target, save its index instead of returning. To find the first copy, continue searching left; to find the last copy, continue searching right.
# - Run this process once for each edge. If neither search finds a match, both results stay -1.

#- Time: O(log n)  Two binary searches, each logarithmic.
#- Space: O(1)  Just a few integers.

# Interview follow ups on the 2nd solution:
#
# Q: How is this different from the First True version?
# A: Same idea. This one is built on the classic template with equality checks and a "keep searching after a match" rule, and the other one is built on a monotonic condition. The First True version is more general because the same helper works for any condition.

#3rd Solution- Binary Search Then Expand (baseline, but O(n) worst case)
from typing import List
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        # Time: O(n) worst case, Space: O(1)
        left, right = 0, len(nums) - 1
        idx = -1
        while left <= right:  #classic template, just find ANY copy of the target
            mid = (left + right) // 2
            if nums[mid] == target:
                idx = mid
                break
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        if idx == -1:  #the target isn't there
            return [-1, -1]
        start = end = idx
        while start > 0 and nums[start - 1] == target:  #walk left while the neighbor is also the target
            start -= 1
        while end < len(nums) - 1 and nums[end + 1] == target:  #walk right while the neighbor is also the target
            end += 1
        return [start, end]

# 3rd Solution Logic:
# - First use binary search to find any index containing target.
# - If no match is found, return [-1, -1].
# - If a match is found, move left from that index while the values still equal target to find the first copy.
# - Then move right while the values still equal target to find the last copy, and return both indexes.
# - This is straightforward, but if many or all values equal target, the two scans can visit the whole array.

#- Time: O(n) worst case  The binary search is O(log n), but expanding over a long run of duplicates can touch all n elements.
#- Space: O(1)  No extra memory.

# Interview follow ups on the 3rd solution:
#
# Q: Why is this not accepted for the problem?
# A: The problem demands O(log n), and in the worst case, like [8,8,8,8,8], the expansion is linear. Two boundary binary searches avoid that.


# ======================================================================================================
#8. Find Minimum in Rotated Sorted Array (LC 153)
# ======================================================================================================

#1. Restate the problem
#"So we're given a sorted array of unique elements that was rotated at some unknown pivot, like [3,4,5,1,2], and we need to return the minimum
# element in O(log n) time."

#2. Clarifying questions
#Are all the elements unique? (If duplicates were allowed, as in LC 154, the "compare with the right end" trick can't always discard half, and the worst case becomes O(n).)
#Can the array be not rotated at all (rotated n times)? (Then the minimum is the first element, and the search should handle it.)
#Do I need the value only, or the index of the minimum (the rotation count)? (They come from the same search.)

#3. Strategy/method, trade offs
#Pattern: First True binary search, comparing every element with the LAST element.
#Why it fits: In a rotated sorted array, everything in the right sorted piece is <= nums[-1] and everything in the left sorted piece is > nums[-1], so the condition goes [False, False, True, True, True] and the first True is the minimum.
#- Alternatives: Scan every element for the min, O(n), or sort the array, O(n log n).
#- I'm going with binary search because the rotation point splits the array into two sorted pieces, so I can throw away half each time and get O(log n).
#- Trade off: Relies on unique values (or at least a clear rotation point) and a sorted-then-rotated array.

#4. Edge cases
#Single element -> that element is the minimum (it's <= nums[-1], itself).
#Array not rotated, like [1,2,3,4,5] -> every element is <= the last one, so the first True is index 0 and the minimum is nums[0].
#Rotated by one, like [5,1,2,3,4] or [2,3,4,5,1] -> the pivot sits at the edge, and the same condition still finds it.
#Two elements, like [2,1] -> works because nums[0] > nums[-1] while nums[1] <= nums[-1].

#PSEUDOCODE
# FUNCTION findMin(nums):
#     left = 0, right = len(nums) - 1, first_true_index = -1
#     WHILE left <= right:
#         mid = (left + right) // 2
#         IF nums[mid] <= nums[last]:            # mid is in the right sorted piece, so it could be the minimum
#             first_true_index = mid, right = mid - 1     # keep looking earlier for the true start of that piece
#         ELSE: left = mid + 1                    # mid is in the left (bigger) piece, the min is to the right
#     RETURN nums[first_true_index]

#1st solution- First True Template (compare with the last element)
from typing import List
class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1
        first_true_index = -1  #first index that sits in the right sorted piece, that's the minimum

        def feasible(i):  #is nums[i] in the right sorted piece (small side)?
            return nums[i] <= nums[-1]  #everything in the right piece is <= the last element, everything in the left piece is bigger than it

        while left <= right:
            mid = (left + right) // 2
            if feasible(mid):  #mid is on the small side, the minimum is at mid or earlier
                first_true_index = mid  #candidate
                right = mid - 1  #keep checking earlier indexes
            else:  #mid is on the big side, so the minimum is further right
                left = mid + 1

        return nums[first_true_index]  #first True is the start of the right sorted piece, which holds the minimum

# 1st Solution Logic:
# - The rotation splits the array into a bigger left piece and a smaller right piece, and the last element always belongs to the smaller piece.
# - So nums[i] <= nums[-1] is False for the whole left piece and True for the whole right piece, which is a monotonic condition.
# - If the middle value is <= the last value, save it and search earlier for the start of the small piece. Otherwise move right, past the big piece.
# - The first True index is where the small piece begins, which is where the array wraps around, so that value is the minimum.
# Tracing [4,5,6,7,0,1,2]: last=2. mid=3 -> 7<=2 False, left=4. mid=5 -> 1<=2 True, store 5, right=4. mid=4 -> 0<=2 True, store 4, right=3. Loop ends -> nums[4] = 0.
# Tracing [1,2,3,4,5] (not rotated): last=5. mid=2 -> 3<=5 True, store 2, right=1. mid=0 -> 1<=5 True, store 0, right=-1. Loop ends -> nums[0] = 1.

#- Time: O(log n)  Every iteration discards half of the window.
#- Space: O(1)  Only a few index variables.

# Interview follow ups on the 1st solution:
#
# Q: Why compare with the last element instead of the first?
# A: The last element always belongs to the small (right) piece, whether or not the array is rotated, so it gives a clean True/False split. The first element is the biggest in a rotated array but also the smallest in an unrotated one, so comparing with it needs a special case.
#
# Q: What changes if the array has duplicates (LC 154)?
# A: When nums[mid] == nums[right] I can't tell which side the minimum is on, so I can only safely shrink by one (right -= 1). The average case is still fast, but the worst case, like all equal values, becomes O(n).
#
#2nd Solution- Converging Pointers (left < right)
from typing import List
class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1  #squeeze the window until one element is left
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:  #mid is in the big left piece, so the minimum must be to the right of mid
                left = mid + 1
            else:  #mid is in the small right piece, mid itself could be the minimum, so keep it
                right = mid
        return nums[left]  #the window shrank to the minimum

# 2nd Solution Logic:
# - Keep a window from left to right and compare the middle value with the value at right.
# - If nums[mid] is bigger than nums[right], a drop must happen somewhere after mid, so the minimum is to the right and left moves to mid + 1.
# - Otherwise the section from mid to right is already in order, so the minimum is at mid or earlier. Move right to mid and keep mid in the window.
# - Continue until left meets right. That position holds the minimum.
# Tracing [3,4,5,1,2]: mid=2 -> 5>2 so left=3. mid=3 -> 1>2 False so right=3. left == right -> nums[3] = 1.

#- Time: O(log n)  The window halves each time.
#- Space: O(1)  Two pointers.

# Interview follow ups on the 2nd solution:
#
# Q: Why right = mid and not mid - 1 here?
# A: Because mid itself might be the minimum. Dropping it could throw the answer away, so it stays in the window and the loop condition is left < right so it still ends.
#
#3rd Solution- Linear Scan (baseline)
from typing import List
class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        res = nums[0]
        for num in nums:  #look at every element once
            res = min(res, num)  #keep the smallest one seen so far
        return res

# 3rd Solution Logic:
# - Start with the first element as the current minimum.
# - Check every element and keep the smallest value seen.
# - This ignores the rotation completely, so it's correct but checks everything.

#- Time: O(n)  Every element is checked once.
#- Space: O(1)  One variable.

# Interview follow ups on the 3rd solution:
#
# Q: Why not just use this?
# A: The problem asks for O(log n). This is a correct baseline, but it doesn't use the sorted-then-rotated structure.


# ======================================================================================================
#9. Find Peak Element (LC 162)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array where neighboring elements are never equal, and we need to return the index of ANY peak, an element strictly greater than its
# neighbors, treating the outside of the array as negative infinity, in O(log n) time."

#2. Clarifying questions
#Can there be several peaks, and may I return any one of them? (Yes, any peak is accepted, which is what lets me binary search.)
#Is it guaranteed that adjacent elements are different? (Yes, that's what makes the "go uphill" argument safe, there are no flat plateaus.)
#Do I return the index or the value? (The index.)

#3. Strategy/method, trade offs
#Pattern: First True binary search on "is this element bigger than its right neighbor?" (follow the slope uphill).
#Why it fits: If nums[mid] < nums[mid + 1] the slope goes up to the right, and since the far right edge counts as negative infinity, a peak must exist to the right. If it goes down, a peak exists at mid or to its left. Either way I can throw away half.
#- Alternatives: Scan every element and check its neighbors, O(n), which is simple but doesn't use the O(log n) hint.
#- I'm going with binary search because following the upward slope always leads to a peak, so half of the array can be discarded each step.
#- Trade off: It finds some peak, not necessarily the largest one. If the question asked for the global maximum, only a full scan would work.

#4. Edge cases
#Single element -> index 0, it's a peak because both sides are negative infinity.
#Strictly increasing array -> the peak is the last element (the last index is treated as True by default).
#Strictly decreasing array -> the peak is the first element.
#Several peaks -> any one is valid, the search just converges to one of them.

#PSEUDOCODE
# FUNCTION findPeakElement(nums):
#     left = 0, right = len(nums) - 1, first_true_index = -1
#     FUNCTION feasible(i):
#         RETURN i is the last index OR nums[i] > nums[i + 1]      # going downhill (or at the edge) means a peak is here or earlier
#     WHILE left <= right:
#         mid = (left + right) // 2
#         IF feasible(mid): first_true_index = mid, right = mid - 1
#         ELSE: left = mid + 1                                       # still going uphill, the peak is further right
#     RETURN first_true_index

#1st solution- First True Template on "bigger than the next element"
from typing import List
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1
        first_true_index = -1  #the first index where we are going downhill, which is a peak

        def feasible(i):  #are we past the uphill slope at i?
            return i == len(nums) - 1 or nums[i] > nums[i + 1]  #the last index is True by default (the right edge is negative infinity), otherwise True when the next element is smaller

        while left <= right:
            mid = (left + right) // 2
            if feasible(mid):  #going downhill (or at the end), so a peak is at mid or somewhere earlier
                first_true_index = mid  #candidate
                right = mid - 1  #look for an earlier peak
            else:  #still going uphill, a peak must be to the right
                left = mid + 1

        return first_true_index

# 1st Solution Logic:
# - Check whether the middle element is bigger than the one after it. The last index counts as True because everything after it is negative infinity.
# - If it is, the array is going down there, so a peak is at mid or earlier: save mid and search left.
# - If it isn't, the array is going up there, so a peak must be somewhere to the right: move left to mid + 1.
# - When the pointers cross, the saved index is a peak: its left neighbor was smaller (we moved past it going uphill) and its right neighbor is smaller (that's why it was True).
# Tracing [1,2,1,3,5,6,4]: mid=3 -> 3>5 False, left=4. mid=5 -> 6>4 True, store 5, right=4. mid=4 -> 5>6 False, left=5. Loop ends -> index 5 (value 6).
# Tracing [1,2,3,1]: mid=1 -> 2>3 False, left=2. mid=2 -> 3>1 True, store 2, right=1. Loop ends -> index 2 (value 3).

#- Time: O(log n)  Half of the window is discarded each iteration.
#- Space: O(1)  Only a few index variables.

# Interview follow ups on the 1st solution:
#
# Q: Why is it correct to throw away the left half when nums[mid] < nums[mid + 1]?
# A: The array goes up at mid, and the right edge is negative infinity, so it has to come back down somewhere to the right. The highest point reached along the way is a peak, so a peak exists on the right.
#
# Q: Does this return the biggest peak?
# A: No, it returns some peak. The problem allows any peak, and that freedom is exactly what makes O(log n) possible.
#
#2nd Solution- Converging Pointers (left < right)
from typing import List
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 0, len(nums) - 1  #squeeze the window until one index is left
        while left < right:
            mid = (left + right) // 2  #mid < right, so mid + 1 is always in range
            if nums[mid] < nums[mid + 1]:  #going uphill, the peak is to the right of mid
                left = mid + 1
            else:  #going downhill, mid itself could be the peak, so keep it
                right = mid
        return left  #the window shrank to one index, which is a peak

# 2nd Solution Logic:
# - Compare the middle element with the one right after it.
# - If the next element is bigger, moving right leads uphill, so a peak exists to the right and left moves to mid + 1.
# - Otherwise the array goes down after mid, so mid or something to its left is a peak. Move right to mid and keep mid.
# - When left equals right, that index is a peak, and it's the one to return.
# Tracing [1,2,1,3,5,6,4]: mid=3 -> 3<5 so left=4. mid=5 -> 6<4 False so right=5. mid=4 -> 5<6 so left=5. left == right -> 5.

#- Time: O(log n)  The window halves each iteration.
#- Space: O(1)  Two pointers.

# Interview follow ups on the 2nd solution:
#
# Q: Why is nums[mid + 1] safe to read?
# A: The loop only runs when left < right, so mid is at most right - 1 and mid + 1 is at most right, which is inside the array.
#
#3rd Solution- Linear Scan (baseline)
from typing import List
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        for i in range(len(nums) - 1):  #check every element against the one after it
            if nums[i] > nums[i + 1]:  #the first place we start going downhill is a peak (we came up to it, or it's the first element)
                return i
        return len(nums) - 1  #never went downhill, so the last element is the peak

# 3rd Solution Logic:
# - Walk through the array from the left and compare each element with the next one.
# - The first time the next element is smaller, the current element is a peak, because the previous elements were all going up (or it is the first element).
# - If we never find a drop, the array is strictly increasing, so the last element is the peak.

#- Time: O(n)  In the worst case, like a strictly increasing array, we check every element.
#- Space: O(1)  No extra memory.

# Interview follow ups on the 3rd solution:
#
# Q: Why is this not the expected answer?
# A: The problem asks for O(log n). The linear scan is correct and a good baseline, but binary search on the slope is faster.


# ======================================================================================================
#10. Arranging Coins (LC 441)
# ======================================================================================================

#1. Restate the problem
#"So we're given n coins, and we want to build a staircase where row k needs exactly k coins, filling rows in order 1, 2, 3, ..., and we need to return
# the number of COMPLETE rows we can build."

#2. Clarifying questions
#Can n be 0 or very large? (n up to 2^31 - 1 is the typical limit, so an O(n) simulation is too slow and I want something logarithmic or constant.)
#Does the last row count if it's only partly filled? (No, only complete rows are counted.)
#Is a closed-form formula acceptable, or do they want the search approach? (I'd mention the formula, but binary search avoids floating point trouble.)

#3. Strategy/method, trade offs
#Pattern: First True binary search on the answer (the number of rows).
#Why it fits: Building k full rows costs k * (k + 1) / 2 coins, and that cost only goes up as k goes up, so "is k rows too many?" goes [False, False, True, True] and I can search for the boundary.
#- Alternatives: Subtract 1, 2, 3, ... from n until it can't be done, O(root n) time, or use the quadratic formula with an integer square root, O(1).
#- I'm going with binary search because it's O(log n) and uses exact integer math, so no floating point errors.
#- Trade off: Slower than the O(1) formula, but simpler to get right and it generalizes to similar "how many fit" problems.

#4. Edge cases
#n = 1 -> one row of 1 coin is complete, so the answer is 1.
#n = 2 -> row 1 uses 1 coin, row 2 needs 2 but only 1 is left, so the answer is 1.
#n = 3 -> rows 1 and 2 use 3 coins exactly, so the answer is 2.
#Large n like 2147483647 -> k * (k + 1) // 2 is fine in Python. In Java or C++ I'd use a long to avoid overflow.

#PSEUDOCODE
# FUNCTION arrangeCoins(n):
#     left = 1, right = n + 1, first_true_index = -1          # n + 1 rows is always too many, so a True always exists
#     FUNCTION feasible(k): RETURN k * (k + 1) // 2 > n        # k full rows would need MORE coins than we have
#     WHILE left <= right:
#         mid = (left + right) // 2
#         IF feasible(mid): first_true_index = mid, right = mid - 1
#         ELSE: left = mid + 1
#     RETURN first_true_index - 1                                # the last k that still fit is right before the first one that doesn't

#1st solution- First True Template (first row count that costs too many coins)
class Solution:
    def arrangeCoins(self, n: int) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 1, n + 1  #candidate row counts, n + 1 rows always costs more than n coins so the search always finds a True
        first_true_index = -1  #smallest number of rows that needs MORE than n coins

        def feasible(k):  #would k full rows need more coins than we have?
            return k * (k + 1) // 2 > n  #sum 1 + 2 + ... + k

        while left <= right:
            mid = (left + right) // 2
            if feasible(mid):  #too many rows, so the answer is below mid, but mid is a candidate for the first "too many"
                first_true_index = mid
                right = mid - 1  #look for a smaller row count that is also too many
            else:  #mid rows still fit, so more rows might fit too
                left = mid + 1

        return first_true_index - 1  #one fewer row than the first count that doesn't fit

# 1st Solution Logic:
# - Building k complete rows costs k * (k + 1) / 2 coins. Define the condition "that cost is greater than n" - it's False for small k and True for large k.
# - Search k from 1 through n + 1. If mid rows cost more than n, save mid and search smaller counts; if they fit, search larger counts.
# - The first True is the smallest row count that doesn't fit, so the number of complete rows is one less than that.
# - Starting right at n + 1 guarantees at least one True exists, so first_true_index is never -1.
# Tracing n=5: left=1, right=6. mid=3 -> 6>5 True, store 3, right=2. mid=1 -> 1>5 False, left=2. mid=2 -> 3>5 False, left=3. Loop ends -> 3-1 = 2.
# Tracing n=8: mid=5 -> 15>8 True, store 5, right=4. mid=2 -> 3 False, left=3. mid=3 -> 6>8 False, left=4. mid=4 -> 10>8 True, store 4, right=3. Loop ends -> 4-1 = 3.

#- Time: O(log n)  The range of candidate row counts is halved each iteration.
#- Space: O(1)  A few integers.

# Interview follow ups on the 1st solution:
#
# Q: Why start right at n + 1 and not n?
# A: With right = n, the case n = 1 never finds a True, since 1 row costs exactly 1 coin, and first_true_index would stay -1. n + 1 rows always cost more than n coins, so a True is guaranteed.
#
# Q: Can you shrink the upper bound?
# A: Yes. k * (k + 1) / 2 > n becomes true by about k = 2 * root n, so the bound could be much smaller, but it doesn't change the big O.
#
#2nd Solution- Classic Template (largest k whose total is <= n)
class Solution:
    def arrangeCoins(self, n: int) -> int:
        # Time: O(log n), Space: O(1)
        left, right = 1, n  #candidate row counts
        while left <= right:
            mid = (left + right) // 2
            coins = mid * (mid + 1) // 2  #coins needed for mid full rows
            if coins == n:  #mid rows use exactly all the coins
                return mid
            elif coins < n:  #mid rows fit with coins to spare, try more rows
                left = mid + 1
            else:  #mid rows need too many coins, try fewer rows
                right = mid - 1
        return right  #when the pointers cross, right is the largest row count that still fits

# 2nd Solution Logic:
# - Pick the middle row count and compute the coins needed for that many full rows.
# - If it equals n exactly, return it. If it's less than n, more rows may fit, so move left. If it's more than n, move right down.
# - If no exact match exists, the pointers cross with right sitting on the largest row count whose cost is still <= n, and left on the first one that costs too much.
# - Return right, which is the number of complete rows.
# Tracing n=5: mid=3 -> 6>5 so right=2. mid=1 -> 1<5 so left=2. mid=2 -> 3<5 so left=3. Loop ends, right=2 -> answer 2.

#- Time: O(log n)  Half of the candidates are dropped each time.
#- Space: O(1)  A few integers.

# Interview follow ups on the 2nd solution:
#
# Q: Why return right and not left?
# A: When the loop ends, left has moved just past the last row count that fits, so right is the largest count with cost <= n. Returning left would be one too many.
#
#3rd Solution- Math Formula
import math
class Solution:
    def arrangeCoins(self, n: int) -> int:
        # Time: O(1), Space: O(1)
        return (math.isqrt(8 * n + 1) - 1) // 2  #solve k * (k + 1) / 2 <= n for the largest whole k using an exact integer root

# 3rd Solution Logic:
# - Complete rows k must satisfy k * (k + 1) / 2 <= n, which rearranges to k^2 + k - 2n <= 0.
# - The positive root of that quadratic is (-1 + root(1 + 8n)) / 2, and we want the largest whole number not above it.
# - Use math.isqrt (an exact integer root) so there is no floating point rounding, then floor with integer division.
# Tracing n=5: 8*5+1=41, isqrt(41)=6, (6-1)//2 = 2. Tracing n=8: 65, isqrt=8, (8-1)//2 = 3.

#- Time: O(1)  A fixed number of arithmetic operations.
#- Space: O(1)  No extra memory.

# Interview follow ups on the 3rd solution:
#
# Q: Why not math.sqrt?
# A: The float version can round the wrong way for large n and give an answer that is off by one. math.isqrt is exact for integers.
#
# Q: Is this better than binary search?
# A: It's faster, but you need to know the formula and the rounding pitfalls. In an interview I'd mention it as an optimization after showing the search.


# ======================================================================================================
#11. Sqrt(x) (LC 69)
# ======================================================================================================

#1. Restate the problem
#"So we're given a non-negative integer x, and we need to return the square root of x rounded DOWN to the nearest integer, without using a built in
# exponent or square root function."

#2. Clarifying questions
#Do I round down (truncate the decimal part), or round to the nearest? (Round down, so the answer is the largest integer whose square is <= x.)
#Is x ever negative? (No, it's non-negative, so 0 is valid and its answer is 0.)
#How big can x get, and am I worried about mid * mid overflowing? (In Python no, but in Java or C++ I'd compare mid <= x // mid or use a long.)

#3. Strategy/method, trade offs
#Pattern: First True binary search on the answer (find the first number whose square is bigger than x).
#Why it fits: Squares only grow as the number grows, so "mid * mid > x" goes [False, False, True, True] and I can search for the boundary. The answer is one before the first True.
#- Alternatives: Try 1, 2, 3, ... until the square passes x, O(root x), or use Newton's method for faster convergence.
#- I'm going with binary search because it's O(log x) with simple integer math.
#- Trade off: Newton's method usually needs fewer iterations, but binary search is easier to get right and explain.

#4. Edge cases
#x = 0 -> answer is 0.
#x = 1 -> answer is 1.
#x = 8 -> 2 (since 2*2 = 4 <= 8 < 9 = 3*3), the decimal part 2.828... is cut off.
#Perfect squares like x = 16 -> exactly 4.
#Large x like 2147395599 -> works in about 31 steps.

#PSEUDOCODE
# FUNCTION mySqrt(x):
#     left = 0, right = x + 1, first_true_index = -1            # x + 1 always squares to more than x, so a True always exists
#     FUNCTION feasible(k): RETURN k * k > x                     # k is too big to be the answer
#     WHILE left <= right:
#         mid = (left + right) // 2
#         IF feasible(mid): first_true_index = mid, right = mid - 1
#         ELSE: left = mid + 1
#     RETURN first_true_index - 1                                 # the largest number whose square is still <= x

#1st solution- First True Template (first number whose square is too big)
class Solution:
    def mySqrt(self, x: int) -> int:
        # Time: O(log x), Space: O(1)
        left, right = 0, x + 1  #candidate answers, x + 1 always squares to more than x so the search always finds a True
        first_true_index = -1  #smallest number whose square is bigger than x

        def feasible(k):  #is k too big (its square passes x)?
            return k * k > x

        while left <= right:
            mid = (left + right) // 2
            if feasible(mid):  #mid is too big, but it's the best "first too big" so far
                first_true_index = mid
                right = mid - 1  #look for a smaller number that is also too big
            else:  #mid * mid <= x, so mid could be the answer, try bigger
                left = mid + 1

        return first_true_index - 1  #the number right before the first one that is too big

# 1st Solution Logic:
# - Define the condition "k * k > x". It's False for small numbers and True once k gets too big.
# - Search from 0 through x + 1. If the middle square is bigger than x, save it and look for a smaller one. If not, move right.
# - The first True is the smallest number whose square is above x, so the integer root (rounded down) is that value minus 1.
# - Starting right at x + 1 guarantees a True exists, including for x = 0 and x = 1.
# Tracing x=8: left=0, right=9. mid=4 -> 16>8 True, store 4, right=3. mid=1 -> 1>8 False, left=2. mid=2 -> 4>8 False, left=3. mid=3 -> 9>8 True, store 3, right=2. Loop ends -> 3-1 = 2.
# Tracing x=0: left=0, right=1. mid=0 -> 0>0 False, left=1. mid=1 -> 1>0 True, store 1, right=0. Loop ends -> 1-1 = 0.

#- Time: O(log x)  The range of candidates is halved each iteration.
#- Space: O(1)  A few integers.

# Interview follow ups on the 1st solution:
#
# Q: Why return first_true_index - 1?
# A: The first True is the smallest number that's too big, so the one just before it is the largest number that still fits, which is the rounded down root.
#
# Q: Can mid * mid overflow?
# A: Not in Python. In Java or C++ I'd write mid > x / mid instead of mid * mid > x, so that nothing exceeds x, or use a 64-bit long.
#
#2nd Solution- Classic Template (return right after the loop)
class Solution:
    def mySqrt(self, x: int) -> int:
        # Time: O(log x), Space: O(1)
        left, right = 0, x  #candidate answers
        while left <= right:
            mid = (left + right) // 2
            square = mid * mid
            if square == x:  #perfect square, exact answer
                return mid
            elif square < x:  #mid is small enough, so the answer is mid or bigger
                left = mid + 1
            else:  #mid is too big
                right = mid - 1
        return right  #no exact match, right ends on the largest number whose square is <= x

# 2nd Solution Logic:
# - Check the middle candidate and square it.
# - An exact match is returned right away. If the square is too small, move left up. If it's too big, move right down.
# - If there's no exact match, left and right cross. Left has moved just past the last number that fits, so right is the largest integer whose square is <= x.
# - Return right, which is x's root rounded down.
# Tracing x=8: mid=4 -> 16>8 right=3. mid=1 -> 1<8 left=2. mid=2 -> 4<8 left=3. mid=3 -> 9>8 right=2. Loop ends -> return 2.

#- Time: O(log x)  Half of the candidates are removed each iteration.
#- Space: O(1)  A few integers.

# Interview follow ups on the 2nd solution:
#
# Q: Why return right instead of left?
# A: When the loop ends left = right + 1, and left is the first number that is too big. The answer must still fit, so it's right.
#
# Q: What if they wanted decimals (like 2.828)?
# A: Binary search on floating point values: keep halving between low and high until the interval is smaller than a tolerance like 1e-6. The structure is the same, but the stopping condition is based on precision rather than crossing pointers.
#
#3rd Solution- Newton's Method
class Solution:
    def mySqrt(self, x: int) -> int:
        # Time: O(log x), Space: O(1)
        if x == 0:  #avoids dividing by 0 below
            return 0
        r = x  #start from a guess that's definitely >= the root
        while r * r > x:  #keep improving while the guess is too big
            r = (r + x // r) // 2  #average the guess with x / guess, the new guess is always closer to the true root
        return r  #the loop stops at the root rounded down

# 3rd Solution Logic:
# - Start with r = x as a first estimate, handling x = 0 separately so we never divide by zero.
# - While r * r is still bigger than x, replace r with the average of r and x // r. Each step lands much closer to the true root.
# - Stop as soon as r * r <= x. Because we started above the root and integer division never undershoots, this r is the root rounded down.
# Tracing x=8: r=8 -> 64>8, r=(8+1)//2=4. 16>8, r=(4+2)//2=3. 9>8, r=(3+2)//2=2. 4>8 False -> return 2.

#- Time: O(log x)  The number of correct digits roughly doubles each step, so it takes very few iterations.
#- Space: O(1)  One variable.

# Interview follow ups on the 3rd solution:
#
# Q: Why does the loop never undershoot the answer?
# A: Starting above the root and only ever moving down, the first time r * r is no longer greater than x, r is the root rounded down. Integer division makes sure each step rounds down rather than overshooting below it.
#
# Q: Binary search or Newton in an interview?
# A: Binary search is easier to write and explain without bugs. Newton is a good follow up to mention because it converges much faster.


# ####################################################################################################
# FILE: Dynamic_Programing_1.py
# ####################################################################################################

#DYNAMIC PROGRAMMING - Solutions
#Template: DP = split a big problem into OVERLAPPING subproblems, solve each subproblem ONCE, and reuse the saved answer.
#Every DP solution has the same 4 parts: STATE (what dp(i) means), BASE CASE (the smallest answers we already know),
#TRANSITION (how a state is built from smaller states), ANSWER (which state is the full problem).

# ======================================================================================================
#TEMPLATES
# ======================================================================================================

#Dynamic Programmming: Top-Down Memoization, Bottom Up Tabulation

Top-Down (Memoization): Big problem -> recurse down -> cache (function remembers its values) to reuse answers to solve subproblems
Bottom-Up (Tabulation): Base cases -> loop up -> fill DP table/array until you reach the final answer.
#cache in Python stores previously computed function results so when the same function gets repeatedly called, we can use our saved answer

from functools import cache
def top_down(n):

    @cache
    def dp(i):

        if i <= 1:                    # Base case: Where recursion stops; returns the known answer for the smallest subproblems.
            return 1

        return dp(i - 1) + dp(i - 2)  # Transition: Calculates the current subproblem using recursive calls to smaller subproblems.

    return dp(n)                      # Start state: Calls dp() with the full problem, recursively breaking it down until it reaches the base cases.


def bottom_up(n):

    dp = [1] * (n + 1)                # Initialize table / base cases: Creates a DP array and fills in the known answers for the smallest subproblems.

    for i in range(2, n + 1):         # Builds answers from smallest to largest.

        dp[i] = dp[i - 1] + dp[i - 2] # Transition: Calculates the current subproblem using previously computed answers in the table.

    return dp[n]                      # Final answer: Returns the DP entry for the full problem.


#Space Optimized: when dp[i] only reads the last 1-2 entries, drop the table and keep just those as variables.
def space_optimized(n):

    prev2, prev1 = 1, 1               # Base cases: dp[i - 2] and dp[i - 1] as plain variables instead of an array.

    for i in range(2, n + 1):

        prev2, prev1 = prev1, prev1 + prev2  # Transition, then slide the two variables forward by one step.

    return prev1                      # Final answer: prev1 holds dp[n].

#Top-Down vs Bottom-Up: same states and same transition, only the ORDER differs. Top-down is the easiest to write (just the recurrence),
#but its recursion depth is as deep as the problem, so very long inputs hit Python's recursion limit. Bottom-up has no recursion.


# ======================================================================================================
#1. Fibonacci Number (LC 509)
# ======================================================================================================

#1. Restate the problem
#"So we're given n, and we need to return the n-th Fibonacci number, where F(0) = 0, F(1) = 1, and every number after that is
# the sum of the two before it."

#2. Clarifying questions
#Will I be asked for many different n in the same run? (Then I keep one shared table and never recompute.)
#Could n be huge, or the answer needed modulo something? (That changes the approach to O(log n), see the follow up.)
#Is deep recursion acceptable here? (Top-down recursion goes n levels deep, which matters for large n.)

#3. Strategy/method, trade offs
#Pattern: Dynamic programming with the Fibonacci recurrence (each value depends on the previous two).
#- Alternatives: Plain recursion repeats the same calculations and takes O(2^n) time.
#- I'm going with DP because @cache or a bottom-up table computes each state once, giving O(n) time.
#- Trade off: Top-down uses O(n) cache and recursion space; bottom-up can reduce this to O(1) by keeping only the last two values.
#4. Edge cases
#n = 0 -> 0.
#n = 1 -> 1.
#Both base cases return i itself, so one line covers them.

#1st solution- Top-Down (Memoization)
from functools import cache
class Solution:
    def fib(self, n: int) -> int:
        # Time: O(n), Space: O(n)
        @cache  #remembers dp(i) after the first time it's computed, so every later call with the same i is just a lookup
        def dp(i):
            if i <= 1:  #Base case: F(0) = 0 and F(1) = 1, so for i = 0 or 1 the answer is i itself
                return i
            return dp(i - 1) + dp(i - 2)  #Transition: F(i) is the sum of the two before it
        return dp(n)  #Start state: ask for the full problem, the recursion breaks it down to the base cases

# 1st Solution Logic:
# Start with dp(n). If i is a base case, return i.
# Otherwise, calculate dp(i - 1) + dp(i - 2) and cache the result. Reuse saved values as the recursion runs, then return dp(n).
#- Time: O(n)  n distinct states, each computed once in O(1).
#- Space: O(n)  the cache plus the recursion stack.

# 1st Solution Follow ups:
# Q: Why is plain recursion so slow?
# A: It recomputes the same subproblems, the call tree doubles every level, so it's exponential. The cache cuts it down to n.
# Q: What's the downside of top-down here?
# A: The recursion goes n levels deep, so a very large n hits Python's recursion limit. Bottom-up avoids that.
#
# Potential interview follow up- What if n is huge, like 10^18, usually modulo something?
# Yes. O(n) is too slow, so I use fast doubling: F(2m) = F(m) * (2F(m+1) - F(m)) and F(2m+1) = F(m)^2 + F(m+1)^2, halving n each step, O(log n).
class Solution:
    def fibFast(self, n: int) -> int:
        # Time: O(log n), Space: O(log n) recursion
        def fd(k):  #returns the pair (F(k), F(k + 1))
            if k == 0:
                return (0, 1)
            a, b = fd(k // 2)  #a = F(m), b = F(m + 1) where m = k // 2
            c = a * (2 * b - a)  #F(2m)
            d = a * a + b * b  #F(2m + 1)
            return (d, c + d) if k % 2 else (c, d)  #odd k = 2m + 1 -> (F(2m+1), F(2m+2)), even k = 2m -> (F(2m), F(2m+1))
        return fd(n)[0]

#2nd Solution- Bottom-Up (Tabulation)
class Solution:
    def fib(self, n: int) -> int:
        # Time: O(n), Space: O(n)
        dp = [0] * (n + 1)  #Initialize table: dp[i] = F(i), all zeros to start so dp[0] = 0 is already filled
        if n > 0:
            dp[1] = 1  #Base case: F(1) = 1 (the guard keeps n = 0 from indexing out of range)
        for i in range(2, n + 1):  #build from the smallest subproblem up
            dp[i] = dp[i - 1] + dp[i - 2]  #Transition: both of these are already filled
        return dp[n]  #Final answer

#2nd Solution Logic:
# Create a table with n + 1 entries and set the base cases: dp[0] = 0 and dp[1] = 1 when n > 0.
# Fill the table from i = 2 to n using the two previous values, then return dp[n].
#- Time: O(n)  one pass.
#- Space: O(n)  the table.

# 2nd Solution Follow ups:
# Q: Why prefer this over top-down?
# A: No recursion limit to worry about, and it leads straight to the space optimization.

#3rd Solution- Space Optimized (the one usually asked)
class Solution:
    def fib(self, n: int) -> int:
        # Time: O(n), Space: O(1)
        prev2, prev1 = 0, 1  #F(0) and F(1) as plain variables
        for _ in range(n):
            prev2, prev1 = prev1, prev1 + prev2  #slide the pair forward: the new F(i - 1) is the old F(i), the new F(i) is their sum
        return prev2  #after n slides, prev2 holds F(n)

#3rd Solution Logic:
# Start with prev2 and prev1 set to F(0) and F(1).
# Repeat n times: add the two values, then shift them forward. Return prev2.
#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 3rd Solution Follow ups:
# Q: Why return prev2 and not prev1?
# A: After n slides the pair holds (F(n), F(n+1)), so prev2 is F(n). That also makes n = 0 return 0 without a special case.


# ======================================================================================================
#2. Best Time to Buy and Sell Stock (LC 121)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of prices by day, and we need to return the maximum profit from buying on one day and selling on a LATER day,
# or 0 if no profit is possible."

#2. Clarifying questions
#Do you want just the profit, or also the buy and sell days? (Then I track the index of the cheapest price and of the best sell day.)
#Might a follow up allow more than one transaction, or a limit like at most 2 or k? (Then I'd switch to a state machine DP, see the 2nd solution.)
#Could prices stream in? (One pass with two variables works online.)

#3. Strategy/method, trade offs
#Pattern: One-pass DP / greedy tracking (keep the cheapest earlier price and the best profit so far).
#- Alternatives: Check every buy-and-sell pair, which takes O(n^2), or use a hold / sold state machine.
#- I'm going with the one-pass approach because each price only needs to be compared with the cheapest price seen before it.
#- Trade off: O(n) time and O(1) space, but this simple version handles only one transaction; the state machine extends to multiple transactions.
#4. Edge cases
#Prices only fall -> best stays 0.
#Single price -> 0.
#Lowest price is on the last day -> no sell day after it, earlier pairs still count.

#1st solution- Bottom-Up, Track the Cheapest Price
from typing import List
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        min_price = prices[0]  #cheapest price seen so far, the best day to have bought
        best = 0  #dp[i - 1] collapsed into one variable: the best profit using the days so far
        for price in prices[1:]:
            best = max(best, price - min_price)  #Transition: keep the old best, or sell today at the cheapest earlier price
            min_price = min(min_price, price)  #update AFTER using it so we never buy and sell on the same day
        return best  #Final answer

# 1st Solution Logic:
# Start with min_price as the first price and best as 0.
# Walk through the remaining prices. Check the profit from selling today, then update the cheapest price seen so far.
# Return best.
#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 1st Solution Follow ups:
# Q: Why update min_price after computing best?
# A: So today's price can't be both the buy and the sell price, the buy has to come from an earlier day.
# Q: Why is this DP and not just a loop?
# A: dp[i] = max(dp[i - 1], prices[i] - min so far) is a recurrence, we just collapsed the table into variables.
#
# Potential interview follow up- What if I can make at most 2 transactions (LC 123)?
# Yes. Extend the state machine: a buy and a sell state for each transaction, where each state builds on the one before it.
from typing import List
class Solution:
    def maxProfitTwo(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        buy1 = buy2 = float("-inf")  #best money while holding the 1st / 2nd share
        sell1 = sell2 = 0  #best money after selling the 1st / 2nd share
        for price in prices:
            buy1 = max(buy1, -price)  #buy the first share (start from 0 money)
            sell1 = max(sell1, buy1 + price)  #sell the first share
            buy2 = max(buy2, sell1 - price)  #buy the second share using what the first sale made
            sell2 = max(sell2, buy2 + price)  #sell the second share
        return sell2

#2nd Solution- State Machine (hold / sold)
from typing import List
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        hold = -prices[0]  #best money while holding a share, we paid prices[0] for it
        sold = 0  #best money while holding nothing (never bought, or already sold)
        for price in prices[1:]:
            hold = max(hold, -price)  #keep holding, or buy today (only ONE transaction, so we start from 0 money)
            sold = max(sold, hold + price)  #stay out, or sell what we hold today
        return sold
#2nd Solution Logic:
# Start with hold = -prices[0] and sold = 0.
# For each later price, update hold (keep or buy), then sold (keep or sell). Return sold.
#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 2nd Solution Follow ups:
# Q: Why show this if the first one is simpler?
# A: It's the same idea as II, III and the cooldown version, only the buy transition changes, so it's the one that generalizes.


# ======================================================================================================
#3. Best Time to Buy and Sell Stock II (LC 122)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of prices by day, and we can buy and sell as many times as we want, holding at most one share at a time,
# and we need to return the maximum total profit."

#2. Clarifying questions
#Is there a transaction fee or a cooldown after selling? (That keeps the state machine but changes the transition.)
#Do you want just the total profit, or also the list of trades? (Then I record the start and end of each rising stretch.)
#Could prices stream in? (Both solutions work online, they only look at yesterday's state.)

#3. Strategy/method, trade offs
#Pattern: State machine DP (track the best result while holding a share and while holding cash).
#- Alternatives: Check every possible sequence of transactions, or use the greedy approach of adding every daily price increase.
#- I'm going with the state machine because it clearly tracks whether I own a share and can be adapted for fees, cooldowns, or transaction limits.
#- Trade off: O(n) time and O(1) space, but it uses more state than the shorter greedy solution.
#4. Edge cases
#Prices only fall -> 0.
#Single price -> 0.
#Prices strictly rising -> last minus first.

#PSEUDOCODE
# FUNCTION maxProfit(prices):
#     hold = -prices[0]                                           # money if we bought on day 0, we are holding a share
#     cash = 0                                                    # money if we hold nothing, nothing bought yet
#     FOR each price in prices from day 1:
#         new_hold = max(hold, cash - price)                      # keep holding, or sell nothing and buy today with our cash
#         new_cash = max(cash, hold + price)                      # stay out, or sell today what we hold
#         hold, cash = new_hold, new_cash                         # update BOTH from the old values, so we don't buy and sell on the same price
#     RETURN cash                                                 # ending without a share is always at least as good

#1st solution- State Machine (hold / cash)
from typing import List
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        hold = -prices[0]  #Base case: best money if we are holding a share after day 0
        cash = 0  #Base case: best money if we hold nothing after day 0
        for price in prices[1:]:
            hold, cash = max(hold, cash - price), max(cash, hold + price)  #Transition: both new values are computed from the OLD hold and cash (tuple assignment evaluates the right side first)
        return cash  #Final answer: we never want to end holding a share

# 1st Solution Logic:
# Start with hold = -prices[0] and cash = 0.
# For each later price, update hold (keep or buy), then cash (keep or sell). Return cash.
#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 1st Solution Follow ups:
# Q: Why compute both new values in one line?
# A: Each new value needs the OLD value of the other. If I updated hold first, cash would use a hold that already includes today's price.
# Q: Why not top-down here?
# A: It works with dp(i, holding), but n can be 30,000, so the recursion would blow the stack. A loop is safer.
#
# Potential interview follow up- What if there is a cooldown of one day after selling (LC 309), or a fee per transaction (LC 714)?
# Yes. Fee: subtract the fee when selling, cash = max(cash, hold + price - fee). Cooldown needs a third state, because after selling you can't buy the next day.
from typing import List
class Solution:
    def maxProfitCooldown(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        hold = -prices[0]  #holding a share
        sold = 0  #just sold today, so tomorrow is a cooldown day
        rest = 0  #holding nothing and free to buy
        for price in prices[1:]:
            prev_sold = sold
            sold = hold + price  #sell today
            hold = max(hold, rest - price)  #keep holding, or buy today (only allowed from rest, not from sold)
            rest = max(rest, prev_sold)  #stay out, or the cooldown from yesterday's sale ended
        return max(sold, rest)

#2nd Solution- Greedy (add up every rise)
from typing import List
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Time: O(n), Space: O(1)
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:  #price went up since yesterday
                profit += prices[i] - prices[i - 1]  #we could have held through that rise, so take it
        return profit
#2nd Solution Logic:
# Start profit at 0. Walk through the prices from the second day and add each increase from the previous day.
# Return the total profit.
#- Time: O(n)  one pass.
#- Space: O(1)  one variable.

# 2nd Solution Follow ups:
# Q: Does this break with a fee or cooldown?
# A: Yes, the greedy only works with no extra rules. The state machine handles them by changing the transitions.


# ======================================================================================================
#4. Pascal's Triangle (LC 118)
# ======================================================================================================

#1. Restate the problem
#"So we're given numRows, and we need to return the first numRows rows of Pascal's triangle, where each number is the sum of the
# two numbers directly above it."

#2. Clarifying questions
#Do you need the whole triangle, or just one specific row? (One row can be built in O(row) space, see the follow up.)
#Will I be asked for many different numRows? (Then I keep one triangle and just extend it.)
#Will values get big enough to overflow? (They grow like binomial coefficients, Java would need long.)

#3. Strategy/method, trade offs
#Pattern: Bottom-up DP (build each row from the previous row).
#- Alternatives: Recursively calculate each cell with memoization, or use the binomial coefficient formula for a single row.
#- I'm going with bottom-up because each middle value depends only on the two values directly above it.
#- Trade off: O(numRows^2) time and space, which matches the size of the triangle we must return.
#4. Edge cases
#numRows = 1 -> [[1]].
#numRows = 2 -> [[1],[1,1]], no middle values to compute.
#Row length is always row index + 1.

#PSEUDOCODE
# FUNCTION generate(numRows):
#     triangle = [[1]]                                            # row 0 is the base case
#     FOR r from 1 to numRows - 1:
#         prev = last row of triangle                             # every new row only needs the row above it
#         row = [1]                                               # first number is always 1
#         FOR c from 1 to r - 1:
#             row.append(prev[c - 1] + prev[c])                   # sum of the two numbers directly above
#         row.append(1)                                           # last number is always 1
#         add row to triangle
#     RETURN triangle

#1st solution- Bottom-Up, Row by Row
from typing import List
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        # Time: O(numRows^2), Space: O(numRows^2)
        triangle = [[1]]  #Base case: row 0
        for r in range(1, numRows):
            prev = triangle[-1]  #the row above, the only thing the new row depends on
            row = [1]  #every row starts with 1
            for c in range(1, r):  #middle values only, columns 1 .. r - 1
                row.append(prev[c - 1] + prev[c])  #Transition: sum of the two numbers directly above
            row.append(1)  #every row ends with 1
            triangle.append(row)
        return triangle

# 1st Solution Logic:
# Start the triangle with [1]. For each new row, add 1 at both ends and fill the middle using the two values above.
# Add each completed row to the triangle, then return it.
#- Time: O(numRows^2)  total number of values.
#- Space: O(numRows^2)  the output itself.

# 1st Solution Follow ups:
# Q: Why loop the middle from 1 to r - 1?
# A: Column 0 and column r are the edges, they're always 1, only the values between need the sum.
# Q: Is the space really needed?
# A: The output is the whole triangle, so yes. If only one row is asked, I only need one row's worth of space.
#
# Potential interview follow up- Pascal's Triangle II (LC 119): return just row k using only O(k) extra space?
# Yes. Keep one row and update it in place from RIGHT to LEFT, so each position still reads the old value from the left neighbor.
from typing import List
class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        # Time: O(rowIndex^2), Space: O(rowIndex)
        row = [1] * (rowIndex + 1)  #start with all ones, the edges stay 1 forever
        for r in range(2, rowIndex + 1):  #rows 0 and 1 are already correct
            for c in range(r - 1, 0, -1):  #right to left, so row[c - 1] is still the previous row's value
                row[c] += row[c - 1]  #new value = old row[c] + old row[c - 1]
        return row

#2nd Solution- Top-Down (cached cell)
from typing import List
from functools import cache
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        # Time: O(numRows^2), Space: O(numRows^2)
        @cache
        def cell(r, c):  #the value at row r, column c
            if c == 0 or c == r:  #Base case: the edges of every row are 1
                return 1
            return cell(r - 1, c - 1) + cell(r - 1, c)  #Transition: the two cells directly above
        return [[cell(r, c) for c in range(r + 1)] for r in range(numRows)]
#2nd Solution Logic:
# Define a cached cell(r, c). Return 1 for the edges; otherwise, add the two cells above.
# Request each cell row by row to build and return the triangle.
#- Time: O(numRows^2)  each cell is computed once.
#- Space: O(numRows^2)  the cache plus the output.

# 2nd Solution Follow ups:
# Q: Why bother with top-down if bottom-up is simpler?
# A: It shows the recurrence directly. For the real answer I'd go with bottom-up since it has no recursion.


# ======================================================================================================
#5. Climbing Stairs (LC 70)
# ======================================================================================================

#1. Restate the problem
#"So we're given n stairs, and each move we can climb 1 or 2 steps, and we need to return how many distinct ways there are to reach the top."

#2. Clarifying questions
#Might the allowed step sizes change, like 1, 2 or 3, or an arbitrary set? (Then the transition sums over every allowed step, see the follow up.)
#Do you want the number of ways, or the actual list of ways? (Listing them is backtracking and the output is exponential.)
#Could the count get big enough to need a modulo? (Python is fine, Java would overflow.)

#3. Strategy/method, trade offs
#Pattern: One-dimensional DP with the Fibonacci recurrence (count ways to reach each step from the previous one or two).
#- Alternatives: Plain recursion repeats subproblems, taking O(2^n), or use a memoized or bottom-up DP table.
#- I'm going with the space-optimized version because each state only needs the previous two values.
#- Trade off: O(n) time and O(1) space, but it only works because the transition uses the last two states.
#4. Edge cases
#n = 1 -> 1.
#n = 2 -> 2 (1+1 or 2).
#Large n -> the O(1) space version avoids both a big table and deep recursion.

#1st solution- Top-Down (Memoization)
from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:
        # Time: O(n), Space: O(n)
        @cache
        def dp(i):  #number of ways to reach step i
            if i <= 1:  #Base case: one way to be at step 0 (do nothing) and one way to reach step 1
                return 1
            return dp(i - 1) + dp(i - 2)  #Transition: arrive from one step below or two steps below
        return dp(n)  #Start state: the top

# 1st Solution Logic:
# Start with dp(n). Return 1 for the base cases.
# Otherwise, add dp(i - 1) and dp(i - 2), caching each result. Return the number of ways to reach n.
#- Time: O(n)  each step is computed once.
#- Space: O(n)  the cache plus the recursion stack.

# 1st Solution Follow ups:
# Q: Why is dp(0) equal to 1 and not 0?
# A: There's exactly one way to stand at the start: do nothing. If it were 0, dp(2) would lose the "one 2-step" way.
# Q: How is this related to Fibonacci?
# A: Same recurrence, shifted by one, dp(n) = F(n + 1).
#
# Potential interview follow up- What if the allowed steps are any set, like {1, 3, 5}? And what about Min Cost Climbing Stairs (LC 746)?
# Yes. Sum over every allowed step instead of two fixed ones. For min cost, the transition takes the cheaper of the two arrivals.
from typing import List
class Solution:
    def climbStairsSteps(self, n: int, steps: List[int]) -> int:
        # Time: O(n * len(steps)), Space: O(n)
        dp = [0] * (n + 1)
        dp[0] = 1  #one way to stand at the start
        for i in range(1, n + 1):
            for s in steps:
                if i - s >= 0:  #can't arrive from a negative step
                    dp[i] += dp[i - s]  #add the ways to reach the step we'd jump from
        return dp[n]

    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Time: O(n), Space: O(1)
        prev2, prev1 = 0, 0  #cost to reach step 0 and step 1 is free, we can start on either
        for i in range(2, len(cost) + 1):  #the top is step len(cost)
            prev2, prev1 = prev1, min(prev1 + cost[i - 1], prev2 + cost[i - 2])  #pay to step off the cheaper arrival
        return prev1

#2nd Solution- Bottom-Up (Tabulation)
class Solution:
    def climbStairs(self, n: int) -> int:
        # Time: O(n), Space: O(n)
        dp = [1] * (n + 1)  #Initialize table: dp[0] = dp[1] = 1 are the base cases, the rest get overwritten
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]  #Transition: both are already filled
        return dp[n]  #Final answer

#2nd Solution Logic:
# Initialize dp with 1s for the base cases.
# Fill from i = 2 to n using the two previous entries, then return dp[n].
#- Time: O(n)  one pass.
#- Space: O(n)  the table.

# 2nd Solution Follow ups:
# Q: Why start the loop at 2?
# A: dp[0] and dp[1] are base cases, the formula needs two earlier values so it can only start at index 2.

#3rd Solution- Space Optimized
class Solution:
    def climbStairs(self, n: int) -> int:
        # Time: O(n), Space: O(1)
        prev2, prev1 = 1, 1  #dp[0] and dp[1]
        for _ in range(2, n + 1):
            prev2, prev1 = prev1, prev1 + prev2  #slide: the new dp[i - 1] is the old dp[i], the new dp[i] is the sum
        return prev1  #prev1 holds dp[n]

#3rd Solution Logic:
# Start prev2 and prev1 at 1, representing the first two base cases.
# From i = 2 to n, add them and shift forward. Return prev1.
#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 3rd Solution Follow ups:
# Q: Which one would you submit?
# A: This one. I'd mention the table version first to show where it comes from.


# ======================================================================================================
#6. House Robber (LC 198)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of money in houses along a street, and we can't rob two adjacent houses, and we need to return the
# maximum amount we can rob."

#2. Clarifying questions
#Do you want just the max amount, or also which houses to rob? (Then I keep the table and walk backwards to rebuild the choices.)
#Is the street always a straight line, or could it be a circle or a tree? (Those are the usual variants, LC 213 and LC 337.)
#Do the houses arrive one at a time? (Two variables work online.)

#3. Strategy/method, trade offs
#Pattern: One-dimensional DP (at each house, choose between skipping it and robbing it).
#- Alternatives: Try every valid combination of houses, or use top-down memoization / a bottom-up table.
#- I'm going with the space-optimized version because each state only depends on the previous two houses.
#- Trade off: O(n) time and O(1) space, but the two-variable approach relies on this limited dependency.
#4. Edge cases
#Single house -> rob it.
#Two houses -> the larger of the two.
#All zeros -> 0.

#PSEUDOCODE
# FUNCTION rob(nums):
#     dp(i) = best money using houses 0..i
#     IF i < 0: RETURN 0                                          # no houses left, nothing to rob
#     skip = dp(i - 1)                                            # we skip house i, so the best is whatever we had up to i - 1
#     take = dp(i - 2) + nums[i]                                  # we rob house i, so house i - 1 is off limits, jump back two
#     RETURN max(skip, take)
#     RETURN dp(len(nums) - 1)                                    # the full street

#1st solution- Top-Down (Memoization)
from typing import List
from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n)
        @cache
        def dp(i):  #best money using houses 0..i
            if i < 0:  #Base case: no houses left
                return 0
            return max(dp(i - 1), dp(i - 2) + nums[i])  #Transition: skip house i, or rob it and add the best from two houses back
        return dp(len(nums) - 1)  #Start state: the whole street

# 1st Solution Logic:
# Start with dp at the last index. If i is below 0, return 0.
# Otherwise, compare skipping the current house with robbing it and adding dp(i - 2). Cache the better result, then return it.
#- Time: O(n)  each prefix is computed once.
#- Space: O(n)  the cache plus the recursion stack.

# 1st Solution Follow ups:
# Q: Why is the greedy "take the bigger of neighbors" wrong?
# A: [2,7,9,3,1] shows it, taking 7 blocks 9 and 2 and the best is 2+9+1. Every choice affects later choices, so we need the DP.
# Q: Why dp(i - 2) and not dp(i - 3)?
# A: If I rob house i the neighbor i-1 is off limits, so the best I can use is up to i-2. Going further back is already covered by dp(i - 2) taking its own best.
#
# Potential interview follow up- Can you return WHICH houses to rob, not just the amount?
# Yes. Build the table, then walk backwards: if dp[i] equals dp[i - 1] the house was skipped, otherwise it was robbed and we jump two houses back.
from typing import List
class Solution:
    def robWithHouses(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        n = len(nums)
        dp = [0] * (n + 1)  #dp[i] = best money using the first i houses
        dp[1] = nums[0]
        for i in range(2, n + 1):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])
        houses = []
        i = n
        while i >= 1:
            if dp[i] == dp[i - 1]:  #the best didn't need house i - 1, so it was skipped
                i -= 1
            else:  #the best used house i - 1
                houses.append(i - 1)
                i -= 2  #its neighbor is off limits
        return houses[::-1]

#2nd Solution- Bottom-Up (Tabulation)
from typing import List
class Solution:
    def rob(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n)
        n = len(nums)
        dp = [0] * (n + 1)  #Initialize table: dp[i] = best money using the FIRST i houses, dp[0] = 0 means no houses (base case)
        dp[1] = nums[0]  #Base case: with one house, rob it
        for i in range(2, n + 1):
            dp[i] = max(dp[i - 1], dp[i - 2] + nums[i - 1])  #Transition: skip this house, or rob it (nums[i - 1] is the i-th house)
        return dp[n]  #Final answer

#2nd Solution Logic:
# Create a table with n + 1 entries. Set dp[0] = 0 and dp[1] = nums[0].
# From i = 2 onward, store the better of skipping or robbing the current house. Return dp[n].
#- Time: O(n)  one pass.
#- Space: O(n)  the table.

# 2nd Solution Follow ups:
# Q: Why is the table size n + 1?
# A: dp[0] is the empty street, it keeps dp[i - 2] valid for the second house without special cases.

#3rd Solution- Space Optimized
from typing import List
class Solution:
    def rob(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        prev2, prev1 = 0, 0  #best money up to two houses back, and up to one house back
        for num in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + num)  #the new best is either skipping this house (prev1) or robbing it on top of prev2
        return prev1

#3rd Solution Logic:
# Start prev2 and prev1 at 0.
# For each house, compare skipping it with robbing it. Update the two values and return prev1.
#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 3rd Solution Follow ups:
# Q: Why is this version worth knowing?
# A: It's the helper that House Robber II reuses twice, one call for each way of cutting the circle.


# ======================================================================================================
#7. Maximum Subarray (LC 53)
# ======================================================================================================

#1. Restate the problem
#"So we're given an integer array, and we need to return the largest sum of any contiguous subarray."

#2. Clarifying questions
#Do you want just the max sum, or also the start and end indices of that subarray? (Then I track where the running sum restarts.)
#Is the array in memory, or does it stream in? (Kadane's algorithm works online with O(1) memory.)
#Would you like to see the divide and conquer version too? (It's O(n log n), and it's the usual follow up.)

#3. Strategy/method, trade offs
#Pattern: Kadane's algorithm (DP that tracks the best subarray ending at the current index).
#- Alternatives: Check every start and end pair, which takes O(n^2), or use divide and conquer in O(n log n).
#- I'm going with Kadane's because each position only needs the best sum ending at the previous position.
#- Trade off: O(n) time and O(1) space, but it returns the maximum sum only; tracking the subarray's indices needs extra variables.
#4. Edge cases
#All negatives -> the answer is the largest single element, which is why dp[i] can restart at nums[i] and why we can't start the best at 0.
#Single element -> that element.
#All positives -> the whole array.

#PSEUDOCODE
# FUNCTION maxSubArray(nums):
#     dp = array of size n                                        # dp[i] = best subarray sum that ends exactly at index i
#     dp[0] = nums[0]                                             # the only subarray ending at 0 is nums[0] itself
#     FOR i from 1 to n - 1:
#         dp[i] = max(nums[i], dp[i - 1] + nums[i])               # start a new subarray here, or extend the one ending just before
#     RETURN max(dp)                                              # the best subarray ends SOMEWHERE, so take the max over all ends

#1st solution- Bottom-Up Table (dp[i] = best sum ending at i)
from typing import List
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n)
        dp = [0] * len(nums)  #Initialize table: dp[i] = best sum of a subarray ending exactly at index i
        dp[0] = nums[0]  #Base case: the only subarray ending at 0 is nums[0]
        for i in range(1, len(nums)):
            dp[i] = max(nums[i], dp[i - 1] + nums[i])  #Transition: restart at i, or extend the best subarray ending at i - 1
        return max(dp)  #Final answer: the best subarray ends somewhere, so take the max over every end

# 1st Solution Logic:
# Start dp[0] at nums[0]. For each later number, compare starting a new subarray with extending the previous one.
# Store the better sum at each index, then return the maximum in dp.
#- Time: O(n)  one pass plus the max.
#- Space: O(n)  the table.

# 1st Solution Follow ups:
# Q: Why max(nums[i], dp[i - 1] + nums[i]) and not always extend?
# A: If dp[i - 1] is negative it only drags the sum down, so starting fresh at nums[i] is better.
# Q: Why not start the best at 0?
# A: With all negatives the answer is the largest single element, a 0 would beat it and be wrong because the subarray must be non empty.
#
# Potential interview follow up- Can you solve it with divide and conquer (the LC follow up)? Or return the indices?
# Yes. Split in half: the best subarray is in the left half, the right half, or crosses the middle. The crossing one is the best suffix of the left plus the best prefix of the right.
from typing import List
class Solution:
    def maxSubArrayDC(self, nums: List[int]) -> int:
        # Time: O(n log n), Space: O(log n)
        def solve(l, r):
            if l == r:  #one element, the only subarray is itself
                return nums[l]
            mid = (l + r) // 2
            left = solve(l, mid)  #best entirely in the left half
            right = solve(mid + 1, r)  #best entirely in the right half
            s, best_left = 0, float("-inf")
            for i in range(mid, l - 1, -1):  #best suffix of the left half, it has to touch mid
                s += nums[i]
                best_left = max(best_left, s)
            s, best_right = 0, float("-inf")
            for i in range(mid + 1, r + 1):  #best prefix of the right half, it has to touch mid + 1
                s += nums[i]
                best_right = max(best_right, s)
            return max(left, right, best_left + best_right)  #or the best subarray that crosses the middle
        return solve(0, len(nums) - 1)

    def maxSubArrayIndices(self, nums: List[int]):
        # Time: O(n), Space: O(1), returns (best sum, start, end)
        best = cur = nums[0]
        start = best_start = best_end = 0
        for i in range(1, len(nums)):
            if cur < 0:  #the running sum can only hurt us, so restart the subarray at i
                cur = nums[i]
                start = i
            else:
                cur += nums[i]
            if cur > best:  #new best, remember where it started and ended
                best, best_start, best_end = cur, start, i
        return best, best_start, best_end

#2nd Solution- Kadane's Algorithm (Space Optimized)
from typing import List
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        cur = best = nums[0]  #cur = dp[i - 1] (best sum ending at the previous index), best = max of all dp so far
        for num in nums[1:]:
            cur = max(num, cur + num)  #Transition: restart at num, or extend the previous subarray
            best = max(best, cur)  #track the best end we've seen
        return best

#2nd Solution Logic:
# Start cur and best at nums[0].
# For each remaining number, update cur by starting fresh or extending the current subarray, then update best. Return best.
#- Time: O(n)  one pass.
#- Space: O(1)  two variables.

# 2nd Solution Follow ups:
# Q: What's the intuition in one sentence?
# A: If the running sum goes negative, drop it, because a negative prefix can never help any later subarray.
# Q: Is this still DP or is it greedy?
# A: It's DP with the table collapsed, the recurrence is the same as the first solution.


# ======================================================================================================
#8. Delete Operation for Two Strings (LC 583)
# ======================================================================================================

#1. Restate the problem
#"So we're given two strings, and in one step we can delete one character from either string, and we need to return the minimum number
# of steps to make the two strings equal."

#2. Clarifying questions
#Do you want just the number of steps, or also the final common string? (Then I rebuild the longest common subsequence from the table.)
#Might a follow up also allow insertions or replacements? (That's Edit Distance, LC 72, same table with a different transition.)
#Is memory tight? (The table is O(m * n), but it only reads the previous row, so two rows are enough.)

#3. Strategy/method, trade offs
#Pattern: Two-string DP (compare the current characters and decide whether to keep both or delete one).
#- Alternatives: Enumerate possible deletions / subsequences, which is exponential, or calculate the longest common subsequence.
#- I'm going with DP because each pair of string positions defines one subproblem, giving O(m * n) time.
#- Trade off: O(m * n) space for the table or cache; a bottom-up version can use O(min(m, n)) space with two rows.
#4. Edge cases
#One string empty -> delete every character of the other.
#Identical strings -> 0.
#No common characters -> m + n.

#PSEUDOCODE
# FUNCTION minDistance(word1, word2):
#     dp(i, j) = min deletions to make word1[i:] and word2[j:] equal
#     IF i == len(word1): RETURN len(word2) - j                   # word1 used up, delete what's left of word2
#     IF j == len(word2): RETURN len(word1) - i                   # word2 used up, delete what's left of word1
#     IF word1[i] == word2[j]: RETURN dp(i + 1, j + 1)            # same character, keep both, no deletion
#     RETURN 1 + min(dp(i + 1, j), dp(i, j + 1))                  # different, delete ONE of them (try both) and pay 1
#     RETURN dp(0, 0)

#1st solution- Top-Down (Memoization)
from functools import cache
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Time: O(m * n), Space: O(m * n)
        m, n = len(word1), len(word2)
        @cache
        def dp(i, j):  #min deletions to make word1[i:] and word2[j:] equal
            if i == m:  #Base case: word1 is used up, everything left in word2 must go
                return n - j
            if j == n:  #Base case: word2 is used up, everything left in word1 must go
                return m - i
            if word1[i] == word2[j]:  #same character, keep it in both and move on, free
                return dp(i + 1, j + 1)
            return 1 + min(dp(i + 1, j), dp(i, j + 1))  #Transition: delete from word1 or from word2, whichever leaves less work, cost 1
        return dp(0, 0)  #Start state: both full strings

# 1st Solution Logic:
# Start with dp(0, 0). If either string ends, return the number of characters left in the other.
# If the characters match, move both indices. Otherwise, try deleting from either string and take the smaller result.
# Cache each index pair, then return the minimum deletions.
#- Time: O(m * n)  m * n distinct (i, j) states, O(1) each.
#- Space: O(m * n)  the cache plus recursion depth m + n.

# 1st Solution Follow ups:
# Q: Why does this relate to the longest common subsequence?
# A: What survives all the deletions is a common subsequence of both strings. Keeping the longest one deletes the fewest, so the answer is m + n - 2 * LCS.
# Q: Any problem with top-down here?
# A: The recursion depth can reach m + n, which can pass Python's default limit of 1000 for long strings. Bottom-up avoids it.
#
# Potential interview follow up- Can you reduce the space, and what about Edit Distance (LC 72)?
# Yes. Each row only reads the row above, so two rows give O(min(m, n)) space. Edit Distance adds insert and replace, where a mismatch takes 1 + min(delete, insert, replace).
class Solution:
    def minDistanceTwoRows(self, word1: str, word2: str) -> int:
        # Time: O(m * n), Space: O(min(m, n))
        if len(word2) > len(word1):
            word1, word2 = word2, word1  #make word2 the shorter one so the rows are short
        m, n = len(word1), len(word2)
        prev = [0] * (n + 1)  #LCS lengths for the previous row of the table
        for i in range(1, m + 1):
            cur = [0] * (n + 1)
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    cur[j] = prev[j - 1] + 1  #matching characters extend the diagonal
                else:
                    cur[j] = max(prev[j], cur[j - 1])  #otherwise the better of dropping a character from either string
            prev = cur
        return m + n - 2 * prev[n]  #everything outside the LCS gets deleted

#2nd Solution- Bottom-Up via Longest Common Subsequence
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # Time: O(m * n), Space: O(m * n)
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]  #Initialize table: dp[i][j] = LCS length of the first i chars of word1 and first j chars of word2, row/column 0 = empty string = 0
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:  #characters match, so the LCS grows by one from the diagonal
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:  #no match, drop the last character of one string or the other, keep the better
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return m + n - 2 * dp[m][n]  #Final answer: every character outside the LCS is deleted, from both strings

#2nd Solution Logic:
# Create an (m + 1) by (n + 1) table initialized to 0.
# Walk through each pair of characters. On a match, use the diagonal + 1; otherwise, take the larger value from above or left.
# Use the LCS length to calculate the deletions: m + n - 2 * dp[m][n].
#- Time: O(m * n)  one table cell at a time.
#- Space: O(m * n)  the table.

# 2nd Solution Follow ups:
# Q: Why m + n - 2 * LCS?
# A: The LCS characters stay in both strings, so each string deletes everything except them: (m - LCS) + (n - LCS).
# Q: Why is the table size (m + 1) by (n + 1)?
# A: Row and column 0 stand for the empty prefix, so the first real character never needs an index check.


# ======================================================================================================
#9. House Robber II (LC 213)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of money in houses arranged in a CIRCLE, so the first and last houses are neighbors, and we can't rob two
# adjacent houses, and we need to return the maximum amount we can rob."

#2. Clarifying questions
#Do you want just the amount, or also which houses? (Then I keep the table of whichever split wins and walk back.)
#Could the neighborhood be a tree instead of a circle in a follow up? (That's House Robber III, see the follow up.)
#Should I reuse the linear House Robber solution, or write the circular logic from scratch? (Reusing it keeps it to one helper and two calls.)

#3. Strategy/method, trade offs
#Pattern: Reduce circular House Robber to two linear DP runs (skip the first house or skip the last).
#- Alternatives: Track the circular constraint directly with extra DP states, or try every valid combination.
#- I'm going with two linear runs because every valid plan must leave at least one of the two endpoints unrobbed.
#- Trade off: O(n) time; slicing uses O(n) extra space, while passing index ranges keeps the extra space at O(1).
#4. Edge cases
#Single house -> rob it. (Both ranges would be empty otherwise, so it needs its own case.)
#Two houses -> the larger one, neighbors in the circle.
#Three houses -> any two are neighbors, so only the largest one.

#PSEUDOCODE
# FUNCTION rob(nums):
#     IF len(nums) == 1: RETURN nums[0]                           # one house, no circle to cut, rob it
#     FUNCTION rob_line(houses): the normal House Robber          # best money on a straight street
#     skip_first = rob_line(nums[1:])                             # house 0 is off limits, so houses 1..n-1 are a straight street
#     skip_last = rob_line(nums[:-1])                             # last house is off limits, so houses 0..n-2 are a straight street
#     RETURN max(skip_first, skip_last)                           # any valid plan avoids at least one of the two ends

#1st solution- Run the Linear Solution Twice (Space Optimized helper)
from typing import List
class Solution:
    def rob(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n) for the slices (O(1) with index ranges)
        def rob_line(houses):  #the House Robber solution on a straight street
            prev2, prev1 = 0, 0
            for num in houses:
                prev2, prev1 = prev1, max(prev1, prev2 + num)
            return prev1
        if len(nums) == 1:  #a single house can't be split, rob it
            return nums[0]
        return max(rob_line(nums[1:]), rob_line(nums[:-1]))  #skip the first house, or skip the last, the best of the two straight streets

# 1st Solution Logic:
# Handle the one-house case. Otherwise, run the linear robber solution twice: once without the first house and once without the last.
# Return the larger result.
#- Time: O(n)  two linear passes.
#- Space: O(n)  the slices, or O(1) if I pass index ranges instead.

# 1st Solution Follow ups:
# Q: Why is checking len(nums) == 1 necessary?
# A: Both slices would be empty and give 0, but robbing the only house is valid.
# Q: Does this double count the plans that skip both ends?
# A: Yes, and that's fine, it's a max, so overlap doesn't change the answer.
#
# Potential interview follow up- House Robber III (LC 337): the houses form a binary tree, can't rob a parent and its child?
# Yes. For each node return a pair: the best if we rob this node, and the best if we skip it. Robbing it forces the children to be skipped, skipping it lets each child take its better option.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

from typing import Optional
class Solution:
    def robTree(self, root: Optional[TreeNode]) -> int:
        # Time: O(n), Space: O(height)
        def dfs(node):  #returns (best if we rob this node, best if we skip this node)
            if not node:
                return (0, 0)
            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)
            rob = node.val + left_skip + right_skip  #robbing this node means both children must be skipped
            skip = max(left_rob, left_skip) + max(right_rob, right_skip)  #skipping it, each child is free to do its best
            return (rob, skip)
        return max(dfs(root))

#2nd Solution- Top-Down on an Index Range
from typing import List
from functools import cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(n)
        if len(nums) == 1:
            return nums[0]
        def run(lo, hi):  #best money using houses lo..hi on a straight street
            @cache
            def dp(i):
                if i < lo:  #Base case: stepped before the first house of this range
                    return 0
                return max(dp(i - 1), dp(i - 2) + nums[i])  #Transition: same as House Robber
            return dp(hi)
        return max(run(0, len(nums) - 2), run(1, len(nums) - 1))  #first..second-to-last, or second..last

#2nd Solution Logic:
# Handle the one-house case. Run cached dp on each range, comparing skipping the current house with robbing it.
# Return the larger result from the two ranges.
#- Time: O(n)  two memoized passes.
#- Space: O(n)  the caches plus recursion.

# 2nd Solution Follow ups:
# Q: Why use index ranges instead of slicing?
# A: Slicing copies the array, ranges keep the extra space down and the idea is the same.


# ======================================================================================================
#10. Unique Paths (LC 62)
# ======================================================================================================

#1. Restate the problem
#"So we're given a grid with m rows and n columns, a robot starts at the top left and wants to reach the bottom right, and it can only
# move right or down, and we need to return the number of different paths."

#2. Clarifying questions
#Might a follow up add obstacles in some cells? (Then a blocked cell has 0 ways, see the follow up.)
#Do you want the number of paths, or the paths themselves? (Listing them is backtracking, and the output is exponential.)
#Is memory tight? (One row of the table is enough, see the 3rd solution.)

#3. Strategy/method, trade offs
#Pattern: Grid DP (each cell's path count comes from the cell above and the cell to the left).
#- Alternatives: Enumerate every possible path, or use the binomial coefficient formula.
#- I'm going with DP because each cell reuses the counts from its two neighboring cells, giving O(m * n) time.
#- Trade off: O(m * n) space for a full table, or O(n) space when keeping only one row.
#4. Edge cases
#Single row or single column -> exactly 1 path.
#1 x 1 grid -> 1 path (already there).
#Large grid -> use the O(n) row version, or the formula.

#1st solution- Top-Down (Memoization)
from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Time: O(m * n), Space: O(m * n)
        @cache
        def dp(r, c):  #number of ways to reach cell (r, c)
            if r == 0 or c == 0:  #Base case: along the top edge or left edge there is only one way, straight
                return 1
            return dp(r - 1, c) + dp(r, c - 1)  #Transition: the last move was down (from above) or right (from the left)
        return dp(m - 1, n - 1)  #Start state: the bottom right corner

# 1st Solution Logic:
# Start with dp at the bottom-right cell. Return 1 for cells on the top row or left column.
# For other cells, add the paths from above and left. Cache each cell and return the destination count.
#- Time: O(m * n)  every cell once.
#- Space: O(m * n)  the cache, plus recursion depth m + n.

# 1st Solution Follow ups:
# Q: Why are edge cells 1?
# A: On the top row you can only have come from the left, and on the left column only from above, so there's a single straight path.
# Q: Why is the answer a sum and not a max?
# A: We're counting paths, and paths ending with a down move and paths ending with a right move are different, so we add them.
#
# Potential interview follow up- What about obstacles (LC 63), or a closed form?
# Yes. Obstacles: a blocked cell has 0 ways, everything else sums its two neighbors. Closed form: every path is m - 1 downs and n - 1 rights in some order, so it's C(m + n - 2, m - 1).
from typing import List
from math import comb
class Solution:
    def uniquePathsWithObstacles(self, grid: List[List[int]]) -> int:
        # Time: O(m * n), Space: O(n)
        m, n = len(grid), len(grid[0])
        row = [0] * n  #ways to reach each cell of the current row
        row[0] = 1 if grid[0][0] == 0 else 0  #the start is reachable only if it isn't blocked
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    row[c] = 0  #blocked cell, no way to be here
                elif c > 0:
                    row[c] += row[c - 1]  #old row[c] is from above, row[c - 1] is from the left
        return row[-1]

    def uniquePathsMath(self, m: int, n: int) -> int:
        # Time: O(min(m, n)), Space: O(1)
        return comb(m + n - 2, m - 1)  #choose which of the m + n - 2 moves are the downs

#2nd Solution- Bottom-Up (Tabulation)
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Time: O(m * n), Space: O(m * n)
        dp = [[1] * n for _ in range(m)]  #Initialize table: every cell starts at 1, which is already right for the first row and first column (base cases)
        for r in range(1, m):
            for c in range(1, n):
                dp[r][c] = dp[r - 1][c] + dp[r][c - 1]  #Transition: from above plus from the left, both already filled
        return dp[m - 1][n - 1]  #Final answer: bottom right

#2nd Solution Logic:
# Initialize the table with 1s along the top row and left column.
# Fill the remaining cells using the sum from above and left. Return the bottom-right entry.
#- Time: O(m * n)  one pass over the grid.
#- Space: O(m * n)  the table.

# 2nd Solution Follow ups:
# Q: Why start from index 1 in both loops?
# A: Row 0 and column 0 are the base cases and already hold 1, the formula needs a cell above and to the left.

#3rd Solution- Single Row (Space Optimized)
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Time: O(m * n), Space: O(n)
        row = [1] * n  #the first row: one way to reach every cell
        for _ in range(1, m):
            for c in range(1, n):
                row[c] += row[c - 1]  #row[c] is still the cell above (old value), row[c - 1] is the cell to the left (already updated)
        return row[-1]

#3rd Solution Logic:
# Initialize one row of n ones.
# For each later row, walk left to right and add the updated left value to the value above. Return the last entry.
#- Time: O(m * n)  one pass over the grid.
#- Space: O(n)  a single row.

# 3rd Solution Follow ups:
# Q: Why can you update in place?
# A: When I update row[c], the old row[c] is the value from above, which is exactly what I need, and row[c - 1] was just updated to the left neighbor's value.


# ======================================================================================================
#11. Minimum Path Sum (LC 64)
# ======================================================================================================

#1. Restate the problem
#"So we're given a grid of non-negative numbers, and we need to find a path from the top left to the bottom right, moving only right or
# down, that minimizes the sum of the numbers on the path, and return that sum."

#2. Clarifying questions
#Do you want just the minimum sum, or also the path itself? (Then I keep the table and walk back from the corner picking the cheaper neighbor.)
#Am I allowed to modify the input grid? (Writing the sums into the grid gives O(1) extra space.)
#Might a follow up allow moving in four directions? (Then DP no longer works in order and it becomes Dijkstra.)

#3. Strategy/method, trade offs
#Pattern: Grid DP for minimum path sum (add the current cell to the cheaper path from above or left).
#- Alternatives: Enumerate every path, which grows exponentially, or use a full 2D DP table.
#- I'm going with DP because each cell only needs the minimum sums from the two cells that can lead into it.
#- Trade off: O(m * n) time; a one-row implementation reduces space from O(m * n) to O(n).
#4. Edge cases
#Single cell -> grid[0][0].
#Single row or column -> just the sum of the line.
#Zeros in the grid -> fine, still non-negative.

#PSEUDOCODE
# FUNCTION minPathSum(grid):
#     dp(r, c) = min sum of a path from (0, 0) to (r, c)
#     IF r == 0 AND c == 0: RETURN grid[0][0]                     # the start, the path is just this cell
#     IF r == 0: RETURN dp(0, c - 1) + grid[0][c]                 # top row, can only have come from the left
#     IF c == 0: RETURN dp(r - 1, 0) + grid[r][0]                 # left column, can only have come from above
#     RETURN grid[r][c] + min(dp(r - 1, c), dp(r, c - 1))         # pay for this cell plus the cheaper way of arriving
#     RETURN dp(m - 1, n - 1)                                     # the bottom right corner

#1st solution- Top-Down (Memoization)
from typing import List
from functools import cache
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        # Time: O(m * n), Space: O(m * n)
        @cache
        def dp(r, c):  #min sum of a path from the top left to cell (r, c)
            if r == 0 and c == 0:  #Base case: the start cell
                return grid[0][0]
            if r == 0:  #top row: the only way in is from the left
                return dp(0, c - 1) + grid[0][c]
            if c == 0:  #left column: the only way in is from above
                return dp(r - 1, 0) + grid[r][0]
            return grid[r][c] + min(dp(r - 1, c), dp(r, c - 1))  #Transition: this cell's cost plus the cheaper of the two ways in
        return dp(len(grid) - 1, len(grid[0]) - 1)  #Start state: the bottom right corner

# 1st Solution Logic:
# Start with dp at the bottom-right cell. Handle the start and edge cells using their only available direction.
# For each interior cell, add its value to the smaller of the paths from above and left. Cache each cell and return the destination sum.
#- Time: O(m * n)  every cell once.
#- Space: O(m * n)  the cache plus recursion depth m + n.

# 1st Solution Follow ups:
# Q: Why is greedy (always step to the smaller neighbor) wrong?
# A: A cheap step now can lead into an expensive region, so the choice has to account for the whole path. The DP compares complete paths into each cell.
# Q: Why do the edges need their own cases?
# A: On the top row there's no cell above and on the left column no cell to the left, so min would index out of range.
#
# Potential interview follow up- Can you do it in O(n) space (or O(1) by modifying the grid)?
# Yes. Each row only needs the row above, so one row updated left to right works. Writing the sums back into the grid makes it O(1) extra space but destroys the input.
from typing import List
class Solution:
    def minPathSumRow(self, grid: List[List[int]]) -> int:
        # Time: O(m * n), Space: O(n)
        m, n = len(grid), len(grid[0])
        row = [0] * n  #min path sums for the current row
        row[0] = grid[0][0]
        for c in range(1, n):
            row[c] = row[c - 1] + grid[0][c]  #the first row can only come from the left
        for r in range(1, m):
            row[0] += grid[r][0]  #the first column can only come from above
            for c in range(1, n):
                row[c] = min(row[c], row[c - 1]) + grid[r][c]  #row[c] is the value from above, row[c - 1] is from the left
        return row[-1]

#2nd Solution- Bottom-Up (Tabulation)
from typing import List
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        # Time: O(m * n), Space: O(m * n)
        m, n = len(grid), len(grid[0])
        dp = [[0] * n for _ in range(m)]  #Initialize table: dp[r][c] = min path sum to reach (r, c)
        dp[0][0] = grid[0][0]  #Base case: the start
        for c in range(1, n):
            dp[0][c] = dp[0][c - 1] + grid[0][c]  #top row: only from the left
        for r in range(1, m):
            dp[r][0] = dp[r - 1][0] + grid[r][0]  #left column: only from above
        for r in range(1, m):
            for c in range(1, n):
                dp[r][c] = grid[r][c] + min(dp[r - 1][c], dp[r][c - 1])  #Transition: cheaper of above or left, plus this cell
        return dp[m - 1][n - 1]  #Final answer

#2nd Solution Logic:
# Create an m by n table and set dp[0][0]. Fill the top row and first column using the running path sum.
# Fill the remaining cells with the current value plus min(above, left). Return dp[m - 1][n - 1].
#- Time: O(m * n)  one pass.
#- Space: O(m * n)  the table.

# 2nd Solution Follow ups:
# Q: How would you recover the actual path?
# A: Start at the bottom right and repeatedly step to whichever of above or left has the smaller dp value, until you reach the start, then reverse it.


# ======================================================================================================
#12. Jump Game (LC 55)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array where nums[i] is the maximum jump length from index i, we start at index 0, and we need to return True if we
# can reach the last index."

#2. Clarifying questions
#Do you want just True or False, or also the sequence of jumps? (The minimum number of jumps is the follow up, Jump Game II.)
#Can I assume the array can be huge, so an O(n^2) approach is out? (That decides table vs greedy.)
#Is memory tight? (Greedy is O(1), the memo and table versions are O(n).)

#3. Strategy/method, trade offs
#Pattern: Greedy reachability (track the furthest index reachable so far).
#- Alternatives: DP checks whether each index can reach the end, taking O(n^2) time; recursion explores jump choices.
#- I'm going with greedy because if I reach an index beyond the furthest reachable position, I know I cannot continue.
#- Trade off: O(n) time and O(1) space, but this works because reaching farther is always at least as useful as reaching less far.
#4. Edge cases
#Single element -> True, we're already at the end.
#A zero in the middle -> only a problem if nothing before it can jump past it.
#First element 0 with more elements -> False.

#PSEUDOCODE
# FUNCTION canJump(nums):
#     dp(i) = can we reach the last index starting from index i
#     IF i >= last index: RETURN True                             # we're at (or past) the end
#     FOR jump from 1 to nums[i]:                                 # try every jump length from here
#         IF dp(i + jump): RETURN True                            # this landing spot can finish the trip
#     RETURN False                                                # no jump from here leads to the end
#     RETURN dp(0)

#1st solution- Top-Down (Memoization)
from typing import List
from functools import cache
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Time: O(n^2), Space: O(n)
        last = len(nums) - 1
        @cache
        def dp(i):  #can we reach the last index starting from index i
            if i >= last:  #Base case: we're already at the end
                return True
            for jump in range(1, nums[i] + 1):  #Transition: try every jump length allowed from i
                if dp(i + jump):  #this landing spot can reach the end
                    return True
            return False  #every jump from here is a dead end (this also covers nums[i] == 0)
        return dp(0)  #Start state

# 1st Solution Logic:
# Start with dp(0). If i reaches the last index, return True.
# Try each allowed jump and check whether it can reach the end. Cache each index; if no jump works, return False.
#- Time: O(n^2)  n states, each tries up to n jumps.
#- Space: O(n)  the cache plus the recursion stack.

# 1st Solution Follow ups:
# Q: Any problem with this one for big inputs?
# A: The recursion can go n deep, which blows Python's recursion limit around 1000, and O(n^2) is slow for 10^4 or more. That's why the greedy is the real answer.
# Q: Why is False cached too?
# A: A dead end is dead no matter who asks, so remembering it stops us exploring it again, which is what makes this polynomial.
#
# Potential interview follow up- Jump Game II (LC 45): the MINIMUM number of jumps to reach the end (reachable guaranteed)?
# Yes. Greedy by levels: track the furthest we can reach with the current number of jumps, and when we pass the end of the current range, take another jump.
from typing import List
class Solution:
    def jump(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        jumps = cur_end = far = 0  #jumps used, the edge of what the current jump count can reach, the furthest we could reach with one more jump
        for i in range(len(nums) - 1):  #we don't need to jump FROM the last index
            far = max(far, i + nums[i])  #best landing spot reachable from anything in the current range
            if i == cur_end:  #we've used up everything the current number of jumps reaches
                jumps += 1  #so we must take one more jump
                cur_end = far  #and the new range extends to the furthest spot we found
        return jumps

#2nd Solution- Bottom-Up (Tabulation, from the end)
from typing import List
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Time: O(n^2), Space: O(n)
        n = len(nums)
        dp = [False] * n  #Initialize table: dp[i] = can we reach the last index from index i
        dp[n - 1] = True  #Base case: from the last index we're already there
        for i in range(n - 2, -1, -1):  #go backwards so every later index is already decided
            for j in range(i + 1, min(n, i + nums[i] + 1)):  #every index we can land on from i
                if dp[j]:  #landing there can finish the trip
                    dp[i] = True
                    break  #one good landing spot is enough
        return dp[0]  #Final answer

#2nd Solution Logic:
# Initialize dp to False and mark the last index True.
# Move backward, marking an index True if any reachable position is True. Return dp[0].
#- Time: O(n^2)  each index may scan many landing spots.
#- Space: O(n)  the table.

# 2nd Solution Follow ups:
# Q: Why go backwards?
# A: dp[i] depends on indices after i, so they must be filled first.

#3rd Solution- Greedy (furthest reach, the one expected in interviews)
from typing import List
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Time: O(n), Space: O(1)
        far = 0  #the furthest index we can reach so far
        for i, jump in enumerate(nums):
            if i > far:  #we're standing on an index we can't actually reach, we're stuck
                return False
            far = max(far, i + jump)  #from i we can reach up to i + jump
        return True

#3rd Solution Logic:
# Start far at 0 and walk left to right. If i is beyond far, the end is unreachable, so return False.
# Otherwise, extend far to the furthest reachable index. If the scan finishes, return True.
#- Time: O(n)  one pass.
#- Space: O(1)  one variable.

# 3rd Solution Follow ups:
# Q: Why is it enough to track only the furthest reach?
# A: Anything between 0 and the furthest reach is reachable, because you can always take a shorter jump than the maximum.
# Q: Why not return True as soon as far reaches the end?
# A: You can, it's a small optimization. The loop already returns True at the end if it never got stuck.


# ======================================================================================================
#13. Predict the Winner (LC 486)
# ======================================================================================================

#1. Restate the problem
#"So we're given an array of scores, two players take turns, player 1 first, and on each turn a player takes a number from either end
# of the array. We need to return True if player 1 can win, where a tie counts as a win for player 1, assuming both play optimally."

#2. Clarifying questions
#Do you want just True or False, or also the winning margin? (The DP already computes the margin, so it's free.)
#Is memory tight? (The interval table is O(n^2), but one row is enough, see the follow up.)
#Might a follow up have more than two players? (Then the state has to track every player's score and the DP gets much harder.)

#3. Strategy/method, trade offs
#Pattern: Interval DP / minimax (track the best score difference the current player can achieve from nums[l..r]).
#- Alternatives: Explore every sequence of left and right picks, which takes O(2^n), or store separate scores for both players.
#- I'm going with score-difference DP because each move can be expressed as the value taken minus the opponent's best difference afterward.
#- Trade off: O(n^2) time and space, but the single score-difference state avoids tracking both players' scores separately.
#4. Edge cases
#Single number -> player 1 takes it, wins (difference is positive).
#Even number of numbers -> see the follow up, player 1 can't lose in the related Stone Game.
#Ties -> difference 0, counts as a win.

#PSEUDOCODE
# FUNCTION predictTheWinner(nums):
#     dp(l, r) = best (my score - opponent score) for the player to move on nums[l..r]
#     IF l == r: RETURN nums[l]                                   # one number left, I take it
#     take_left = nums[l] - dp(l + 1, r)                          # I take the left number, then the opponent is the one to move on the rest
#     take_right = nums[r] - dp(l, r - 1)                         # I take the right number, same idea
#     RETURN max(take_left, take_right)                           # I pick whichever leaves me the bigger lead
#     RETURN dp(0, n - 1) >= 0                                    # player 1 wins or ties if their lead is not negative

#1st solution- Top-Down (Memoization)
from typing import List
from functools import cache
class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        # Time: O(n^2), Space: O(n^2)
        @cache
        def dp(l, r):  #best (my score - opponent's score) for whoever moves now on nums[l..r]
            if l == r:  #Base case: one number left, the player to move takes it
                return nums[l]
            return max(nums[l] - dp(l + 1, r), nums[r] - dp(l, r - 1))  #Transition: take an end, then the OPPONENT is the one to move, so their lead gets subtracted
        return dp(0, len(nums) - 1) >= 0  #Start state: player 1 moves first, a lead of 0 or more is a win

# 1st Solution Logic:
# Start with dp(0, n - 1). If only one number remains, return it.
# Otherwise, compare taking the left or right end, subtracting the opponent's best result. Cache each range and return whether the final score difference is nonnegative.
#- Time: O(n^2)  n^2 ranges, O(1) each.
#- Space: O(n^2)  the cache plus recursion depth n.

# 1st Solution Follow ups:
# Q: Why subtract the opponent's dp instead of adding?
# A: dp is the lead of whoever moves. After my move the opponent is that player, so whatever lead they get is what I lose.
# Q: Why is a difference enough, and I don't need both scores?
# A: I only need to know if my total is at least theirs, and the difference carries exactly that, with the total fixed.
#
# Potential interview follow up- Can you save space? What about Stone Game (LC 877), where the piles are even in count?
# Yes. Each row of the table only reads the row below it, so a single array works. For Stone Game the first player can always pick all the even indexed piles or all the odd indexed ones, whichever is bigger, so the answer is always True.
from typing import List
class Solution:
    def predictTheWinnerRow(self, nums: List[int]) -> bool:
        # Time: O(n^2), Space: O(n)
        n = len(nums)
        dp = nums[:]  #dp[r] holds dp[l][r] for the current l, it starts as dp[i][i] = nums[i]
        for l in range(n - 2, -1, -1):
            for r in range(l + 1, n):
                dp[r] = max(nums[l] - dp[r], nums[r] - dp[r - 1])  #dp[r] (old) = dp[l + 1][r], dp[r - 1] (already updated) = dp[l][r - 1]
        return dp[n - 1] >= 0

#2nd Solution- Bottom-Up (Interval DP)
from typing import List
class Solution:
    def predictTheWinner(self, nums: List[int]) -> bool:
        # Time: O(n^2), Space: O(n^2)
        n = len(nums)
        dp = [[0] * n for _ in range(n)]  #Initialize table: dp[l][r] = best lead for the player to move on nums[l..r]
        for i in range(n):
            dp[i][i] = nums[i]  #Base case: one number left, take it
        for l in range(n - 2, -1, -1):  #l goes from the right end back to 0 so dp[l + 1][...] is already filled
            for r in range(l + 1, n):  #r goes left to right so dp[l][r - 1] is already filled
                dp[l][r] = max(nums[l] - dp[l + 1][r], nums[r] - dp[l][r - 1])  #Transition: take the left or right end
        return dp[0][n - 1] >= 0  #Final answer

#2nd Solution Logic:
# Create an n by n table and fill the diagonal with nums[i].
# Build answers for longer ranges, moving l backward and comparing taking the left or right end. Return dp[0][n - 1] >= 0.
#- Time: O(n^2)  one cell per range.
#- Space: O(n^2)  the table.

# 2nd Solution Follow ups:
# Q: Why loop l backwards?
# A: dp[l][r] needs dp[l + 1][r], which is in a later row, so later rows must be done first.
# Q: Why only fill the upper triangle?
# A: A range needs l <= r, anything below the diagonal isn't a valid range.



# ####################################################################################################
# FILE: hash_map_solutions_revised.py
# ####################################################################################################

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



# ####################################################################################################
# FILE: MonotonicStack_PrefixSum_1.py
# ####################################################################################################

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



# ####################################################################################################
# FILE: sliding_windows_1.py
# ####################################################################################################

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
#Pattern: Fixed-size window with a distinctness condition.
#- Alternatives: Rebuild the sum and set for every window in O(n * k) time.
#- Chosen strategy: Use a fixed-size window, a running sum, and a frequency map. Add the incoming value and remove the outgoing value.
#- Why: The frequency map's number of keys tells whether all k values are distinct, while the running sum updates in O(1) average time per slide.
#- Trade off: O(n) time and O(k) space; the map uses extra space but avoids rebuilding each window.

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
#Pattern: Fixed-size window; maximize the sum of k consecutive elements.
#- Alternatives: Recalculate each window in O(n * k) time, or use prefix sums in O(n) time and O(n) space.
#- Chosen strategy: Use a running sum for the current k-element window. Add the incoming value and subtract the outgoing value.
#- Why: The window size is fixed, so the largest sum gives the largest average, and each slide needs only two updates.
#- Trade off: O(n) time and O(1) space; prefix sums are more useful for repeated range-sum queries.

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
#Pattern: Dynamic window; find the shortest subarray whose sum is at least the target.
#- Alternatives: Check every subarray in O(n^2) time, or use prefix sums with binary search in O(n log n) time and O(n) space.
#- Chosen strategy: Use two pointers and a running sum. Expand r, then shrink l while the sum is at least the target.
#- Why: All values are positive, so shrinking the left side decreases the sum and lets the window find the shortest valid range.
#- Trade off: O(n) time and O(1) space; this sliding-window method does not generally work with negative values.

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
#Pattern: Transform end removals into finding the longest middle subarray with a target sum.
#- Alternatives: Try every prefix and suffix combination in O(n^2) time, or use a prefix-sum hash map in O(n) time and O(n) space.
#- Chosen strategy: Set target = total - x, then use a dynamic window and running sum to find the longest subarray with that sum.
#- Why: Removing elements from both ends leaves one contiguous middle section; keeping the longest valid middle minimizes removals.
#- Trade off: O(n) time and O(1) space; the sliding-window approach relies on positive values.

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
#Pattern: Dynamic substring window with no repeated characters.
#- Alternatives: Check every substring, or use a last-seen index map to jump l past a repeated character.
#- Chosen strategy: Use a sliding window and a hash set of its characters. Move l and remove characters until the repeated character is gone, then add the new character.
#- Why: The set gives average O(1) membership checks and keeps the current window free of duplicates.
#- Trade off: O(n) time and O(k) space for k distinct characters; a last-seen index map can move l in one step.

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
#Pattern: Dynamic window; find the longest subarray containing no zeros.
#- Alternatives: Track the current consecutive run of ones in a single pass using O(1) space.
#- Chosen strategy: Use two pointers and a zero counter. Expand r and shrink l while the window contains a zero.
#- Why: The zero counter identifies when the window is invalid and when shrinking restores the all-ones condition.
#- Trade off: O(n) time and O(1) space; a running streak is simpler for this version, while the window extends to allowing up to k zeros.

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
#Pattern: One-pass minimum-so-far scan; maximize the difference between a later price and an earlier price.
#- Alternatives: Check every buy/sell pair in O(n^2) time, or use a suffix-minimum array in O(n) time and O(n) space.
#- Chosen strategy: Scan once while tracking the minimum price so far and the maximum profit.
#- Why: The buy day must come before the sell day, so only the lowest earlier price is needed for each sale day.
#- Trade off: O(n) time and O(1) space; only the minimum price and best profit are stored.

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
#Pattern: One-pass duplicate detection.
#- Alternatives: Sort and compare neighbors in O(n log n) time, or compare every pair in O(n^2) time.
#- Chosen strategy: Use a hash set of seen values. Return True if the current value is already present; otherwise add it.
#- Why: Hash-set membership checks take O(1) average time and avoid comparing each value with all previous values.
#- Trade off: O(n) time and O(n) space; sorting uses less extra space if modifying the input is allowed.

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
#Pattern: Sliding window; detect duplicates whose indices are at most k apart.
#- Alternatives: Use a hash map from value to its latest index in O(n) time and O(n) space, or check the next k positions in O(n * k) time.
#- Chosen strategy: Use a sliding-window hash set. Check nums[r], add it, then remove nums[r - k] when it leaves the allowed range.
#- Why: The set contains only the previous k values, so a match in the set is automatically within the allowed index distance.
#- Trade off: O(n) time and O(min(n, k)) space; the set can use less memory than a hash map when k is small.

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



# ####################################################################################################
# FILE: Two_Pointer_1.py
# ####################################################################################################

#TWO POINTERS - Solutions
#Template: use two indexes to walk through the data in one pass instead of re-scanning it. Two flavors:
#OPPOSITE direction (l starts at the front, r at the back, they move toward each other) and
#SAME direction (slow and fast, fast scans ahead and slow marks where the next good element goes). TIME COMPLEXITY IS USUALLY O(n), SPACE O(1).



# ======================================================================================================
#TEMPLATES
# ======================================================================================================

#Opposite direction (l and r move toward each other):
def opposite_direction(a):
    l, r = 0, len(a) - 1  #one pointer at each end
    while l < r:  #stop when they meet or cross
        #...compare / swap / decide using a[l] and a[r]...
        l += 1  #move whichever pointer(s) the problem says, here both inward
        r -= 1

#Same direction (slow and fast):
def same_direction(a):
    slow = 0  #slow = where the next kept element goes
    for fast in range(len(a)):  #fast scans every element once
        if a[fast] != 0:  #(whatever "keep this one" means for the problem)
            a[slow] = a[fast]  #write it at slow's spot
            slow += 1  #and move slow forward
    return slow  #slow = how many we kept

#Fast and slow on a linked list (fast jumps 2 nodes, slow jumps 1):
def fast_slow(head):
    slow = fast = head  #same starting point
    while fast and fast.next:  #fast needs two nodes ahead to jump
        fast = fast.next.next
        slow = slow.next
    return slow  #when fast hits the end, slow is at the middle


# ======================================================================================================
#1. Valid Palindrome (LC 125)
# ======================================================================================================
#https://leetcode.com/problems/valid-palindrome/

#1. Restate the problem
#"So we're given a string, and we need to return True if it reads the same forward and backward once we ignore everything that isn't a
# letter or a number, and ignore upper vs lower case."

#2. Clarifying questions
#Is the string ASCII only, or could it have unicode letters? (isalnum() handles unicode, a manual a-z check does not.)
#Can I build a cleaned copy, or do you need O(1) extra space? (That decides two pointers vs join + reverse.)
#Can I use built ins like isalnum() and [::-1], or should I write the check by hand? (Decides whether I need the helper function version.)

#3. Strategy/method, trade offs
#Pattern: Opposite direction two pointers, moving inward from both ends.
#Why it fits: A palindrome compares matching characters from the outside in, and skipping non-alphanumeric characters lets the pointers find the next characters that matter.
#- Alternatives I considered: Clean the string with join(), lowercase it, and compare it with its reverse. This is shorter but creates extra strings.
#- I'm going with: Opposite direction pointers because they compare in place and can stop at the first mismatch.
#- Trade off: The pointer logic is a little longer because I need to skip invalid characters and check that l < r. It uses O(1) extra space instead of O(n).
#4. Edge cases
#Only punctuation or spaces like " " or ".," -> nothing is left to compare, so it's a palindrome, return True.
#Digits mixed with letters like "0P" -> '0' and 'p' are different, return False.
#Single character -> True.
#Different case like "Aa" -> equal once lowercased, True.

#PSEUDOCODE
# FUNCTION isPalindrome(s):
#     l = 0, r = len(s) - 1
#     WHILE l < r:
#         WHILE l < r AND s[l] is not alphanumeric: l += 1       # skip junk on the left, l < r so the pointers can't cross while skipping
#         WHILE l < r AND s[r] is not alphanumeric: r -= 1       # skip junk on the right
#         IF lowercase(s[l]) != lowercase(s[r]): RETURN False    # two real characters that don't match, can't be a palindrome
#         l += 1, r -= 1                                         # they matched, move both inward
#     RETURN True                                                # every pair matched

#1st solution- Opposite Direction Two Pointers
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Time: O(n), Space: O(1)
        l = 0
        r = len(s) - 1
        while l < r:
            while l < r and not s[l].isalnum(): #checks if l pointer is not alphanumeric
                l += 1 #moving it forward
            while l < r and not s[r].isalnum(): #checks if r pointer is not alphanumeric
                r -= 1 #moving it backward
            #now we have valid alphanumeric characters, we compare left and right characters, ignoring the case by converting both to lowercase
            if s[l].lower() != s[r].lower(): #if left and right characters are different
                return False #exits the entire function
            #if the check passes, skip the if body and continue the loop
            #move both pointers inwards -
            l += 1
            r -= 1
        return True #if the entire loop passes all our checks, our string is a palindrome

# 1st Solution Logic:
# Use two pointers: l at index 0, r at the last index.
# Move l right and r left past anything that isn't a letter or number (keep l < r so they can't cross).
# Lowercase both characters and compare. If they differ, return False.
# If they match, move both inward and repeat. Everything outside l and r is already matched or skipped.
# If the pointers meet or cross with no mismatch, return True.
# Tracing "Aba,": r skips ',' and lands on 'a'. 'A' vs 'a' match. l=1, r=1 -> stop -> True.

#- Time: O(n)  each pointer only moves inward, every character is looked at once.
#- Space: O(1)  two index variables.

# 1st Solution Follow ups:
# Q: Why do the inner while loops also check l < r?
# A: Otherwise a string made only of punctuation would run the pointers past each other and index out of range.
#
# Potential interview follow up- Valid Palindrome II (LC 680): you can delete at most ONE character, can it become a palindrome?
# Yes. Run the same two pointers, and on the first mismatch try skipping either the left or the right character, and check if the rest is a palindrome.
class Solution:
    def validPalindromeII(self, s: str) -> bool:
        # Time: O(n), Space: O(1)
        def is_pal(l, r):  #plain palindrome check on s[l..r]
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]:  #first mismatch: we get ONE deletion, try dropping the left or the right character
                return is_pal(l + 1, r) or is_pal(l, r - 1)
            l += 1
            r -= 1
        return True

#2nd Solution- Clean the String, Compare to its Reverse
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Time: O(n), Space: O(n)
        #use a generator expression to create a new string
        # Create a new string using .join() on the empty separator '' to combine characters without spaces
        # and a generator expression: new_list = [expression for item in iterable if condition]
        # it loops through each character in s, filters out anything that isn't a letter or number,
        # and converts the remaining characters to lowercase, finally joins them together into new_string.
        new_string = ''.join(c.lower() for c in s if c.isalnum())
        return new_string == new_string[::-1] #a palindrome equals its own reverse, [::-1] makes the reversed copy
        #same thing written out: if new_string != new_string[::-1]: return False, then return True

# 2nd Solution Logic:
# Keep only the letters and numbers, lowercase them, and join them into one string.
# Reverse that string with [::-1] and compare it to the original. Equal means palindrome.

#- Time: O(n)  one pass to clean, one pass to reverse and compare.
#- Space: O(n)  the cleaned string and its reversed copy.

# 2nd Solution Follow ups:
# Q: Why prefer the two pointer version?
# A: Same time, but it needs no extra copy, and it can stop at the first mismatch instead of cleaning the whole string first.

#3rd Solution- Two Pointers with a Hand Written Helper (no isalnum)
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Time: O(n), Space: O(1)
        def is_alphanumeric(c): #c is the input the function receives
            return ('a' <= c <= 'z') or ('A' <= c <= 'Z') or ('0' <= c <= '9') #a-z, A-Z or 0-9 only
        l, r = 0, len(s) - 1
        while l < r:
            while l < r and not is_alphanumeric(s[l]): #if not alphanumeric skip over
                l += 1
            while l < r and not is_alphanumeric(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l += 1
            r -= 1
        return True

#3rd Solution Logic: same walk as the 1st solution, but the "is it a letter or number" check is our own helper using character ranges instead of isalnum().


# ======================================================================================================
#2. Middle of the Linked List (LC 876)
# ======================================================================================================
#https://leetcode.com/problems/middle-of-the-linked-list/

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

#1. Restate the problem
#"So we're given the head of a singly linked list, and we need to return the middle node, and if there are two middle nodes, the second one."

#2. Clarifying questions
#Can I just traverse the list, or am I allowed to modify it? (Fast and slow only reads it, either way.)
#Could the list be huge or come as a stream, so counting it first is a problem? (Fast and slow finds the middle in one pass without knowing the length.)
#Is the list guaranteed to have no cycle? (A cycle would make the fast pointer loop forever, that's the cycle detection problem.)

#3. Strategy/method, trade offs
#Pattern: Fast and slow pointers on a linked list (fast moves 2 nodes, slow moves 1).
#Why it fits: The fast pointer travels twice as far, so when it reaches the end, the slow pointer has traveled halfway.
#- Alternatives I considered: Count all nodes, then walk n // 2 steps (two passes), or store the nodes in an array (O(n) extra space).
#- I'm going with: Fast and slow pointers because they find the middle in one pass without needing the list length first.
#- Trade off: The loop condition must check both fast and fast.next so the fast pointer can safely move two nodes.
#4. Edge cases
#Single node -> that node.
#Two nodes -> the second one (the second middle).
#Odd length -> the exact middle. Even length -> the second of the two middle nodes.

#1st solution- Fast and Slow Pointers
from typing import Optional
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(n), Space: O(1)
        slow = fast = head #same starting point

        while fast and fast.next: #while the fast node and the node after it both exist
            fast = fast.next.next #move the fast node forward by 2 nodes
            slow = slow.next #move the slow node forward by 1 node
        return slow #return the middle, which is the SECOND middle for an even number of nodes, exactly what the problem asks for

        #fast -> True (a node exists)
        #fast.next -> False (no next node exists)
        #while the fast node exists and a node after it exists, keep looping

# 1st Solution Logic:
# Start slow and fast both at head.
# Each loop, move fast two nodes and slow one node, as long as fast and fast.next both exist.
# Fast moves twice as fast, so when it reaches the end, slow is halfway, in the middle.
# Odd length: slow is the exact middle. Even length: slow is the second of the two middle nodes.
# Tracing 1->2->3->4->5: slow 1, fast 1 -> slow 2, fast 3 -> slow 3, fast 5 -> stop, return 3.

#- Time: O(n)  one pass, fast visits about n nodes.
#- Space: O(1)  two pointers.

# 1st Solution Follow ups:
# Q: Why check fast and fast.next, and not only fast.next?
# A: For an even length fast becomes None, and asking None for .next would crash, so I check fast first.
#
# Potential interview follow up- What if I need the FIRST middle for even lengths? And what's the other famous use of fast and slow (cycle detection)?
# Yes. First middle: stop one step earlier, loop while fast.next and fast.next.next exist. Cycle: if fast ever catches up to slow, there's a loop, and if fast hits the end, there isn't.
from typing import Optional
class Solution:
    def firstMiddleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(n), Space: O(1)
        slow = fast = head
        while fast.next and fast.next.next:  #stop one jump earlier than the original so slow lands on the first middle
            fast = fast.next.next
            slow = slow.next
        return slow

    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Time: O(n), Space: O(1)
        slow = fast = head
        while fast and fast.next:
            fast = fast.next.next  #fast moves 2
            slow = slow.next  #slow moves 1
            if fast is slow:  #fast lapped slow inside a loop, so there's a cycle
                return True
        return False  #fast reached the end, no cycle

#2nd Solution- Count the Nodes, Then Walk
from typing import Optional
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(n), Space: O(1)
        n = 0
        node = head
        while node:  #pass 1: count the nodes
            n += 1
            node = node.next
        node = head
        for _ in range(n // 2):  #pass 2: walk n // 2 steps, that lands on the middle (the second middle if n is even)
            node = node.next
        return node

# 2nd Solution Logic:
# Pass 1: count the nodes, n.
# Pass 2: from head, move n // 2 steps and return that node.
# n = 5 -> 2 steps -> the 3rd node. n = 6 -> 3 steps -> the 4th node, the second middle.

#- Time: O(n)  two passes, still linear.
#- Space: O(1)  a counter and a pointer.

# 2nd Solution Follow ups:
# Q: Why use fast and slow if this also works?
# A: This needs two passes. Fast and slow finds the middle in one, which matters when the list is long or traversal is expensive.


# ======================================================================================================
#3. Palindrome Number (LC 9)
# ======================================================================================================
#https://leetcode.com/problems/palindrome-number/

#1. Restate the problem
#"So we're given an integer x, and we need to return True if it reads the same forward and backward."

#2. Clarifying questions
#Can I convert the integer to a string, or do you want it with pure math? (That decides string two pointers vs reversing half the number.)
#Is the input a 32 bit int, and would reversing the whole number overflow? (Reversing half the number avoids that in Java or C++.)
#Is O(1) extra space required? (The string versions use O(d) for the digits string, the math version uses O(1).)

#3. Strategy/method, trade offs
#Pattern: Opposite direction two pointers on the number converted to a string.
#Why it fits: A palindrome has matching digits at opposite ends, so I can compare the first and last digits and move inward.
#- Alternatives I considered: Compare the string with s[::-1], which is shorter but creates a reversed copy; or reverse half the number with math to use O(1) space.
#- I'm going with: String + two pointers because it's straightforward and avoids building a second reversed string.
#- Trade off: Converting x to a string still costs O(d) extra space. The math approach avoids that but needs more careful digit handling.
#4. Edge cases
#Negative numbers -> never a palindrome, the minus sign only exists on one side.
#0 -> True. Single digit -> True.
#Ends in 0 like 10 or 120 -> False, a number can't start with 0.

#1st solution- Two Pointers on the String
class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Time: O(d), Space: O(d) for the digits string (d = number of digits)
        #opposite direction two pointers, compares from both ends without making a reversed copy or modifying anything
        s = str(x) #str(x) of a negative number starts with '-', which can never match the last digit, so negatives return False on their own
        l, r = 0, len(s) - 1
        while l < r:
            if s[l] != s[r]: #can compare the characters from opposite ends without making a copy
                return False
            l += 1
            r -= 1
        return True

# 1st Solution Logic:
# Turn the number into a string, then use two pointers: l at the first digit, r at the last.
# If the digits differ, return False. If they match, move both inward.
# When the pointers meet or cross, everything matched, so return True.
# Tracing 121: '1' vs '1' match, l=1 and r=1 -> stop -> True. Tracing -121: '-' vs '1' -> False.

#- Time: O(d)  each digit is looked at once.
#- Space: O(d)  the string from str(x), but no second reversed string.

# 1st Solution Follow ups:
# Q: Is this really O(1) space?
# A: No, str(x) itself holds d characters. The two pointers just avoid making a second, reversed copy.
#
# Potential interview follow up- Can you solve it without converting the integer to a string?
# Yes. Reverse only the second half of the digits with % 10 and // 10 until the reversed half is at least as big as what's left, then compare. No overflow, O(1) space.
class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Time: O(log10 x), Space: O(1)
        if x < 0 or (x % 10 == 0 and x != 0):  #negatives are out, and a number ending in 0 would need to start with 0
            return False
        rev = 0  #the reversed second half, built digit by digit
        while x > rev:  #stop once we've peeled off half the digits
            rev = rev * 10 + x % 10  #take the last digit of x and push it onto rev
            x //= 10  #drop that digit from x
        return x == rev or x == rev // 10  #even digit count: x == rev. Odd digit count: rev has the middle digit extra, so drop it with // 10

#2nd Solution- Compare to the Reversed String
class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Time: O(d), Space: O(d)
        # easy way, but less space efficient: creates a new string in memory
        s = str(x)
        return s == s[::-1]

# 2nd Solution Logic:
# Turn the number into a string, reverse it with [::-1], and compare. Equal means palindrome.
# A negative number never equals its reverse because of the '-'.

#- Time: O(d)  one pass to reverse, one to compare.
#- Space: O(d)  the string plus its reversed copy.

# 2nd Solution Follow ups:
# Q: When would you pick this?
# A: When readability matters more than memory. It's the shortest correct version.


# ======================================================================================================
#4. Squares of a Sorted Array (LC 977)
# ======================================================================================================
#https://leetcode.com/problems/squares-of-a-sorted-array/

#1. Restate the problem
#"So we're given an integer array sorted in non-decreasing order, and we need to return an array of the squares of each number, also sorted."

#2. Clarifying questions
#Can I return a new array, or does it have to be done in place? (The two pointer version fills a new array, in place is much harder.)
#Is O(n) time required, or is O(n log n) with a sort fine? (That decides two pointers vs square then sort.)
#Could the values be big enough that squaring overflows a 32 bit int? (Python doesn't care, Java would need a long.)

#3. Strategy/method, trade offs
#Pattern: Opposite direction two pointers, filling a result array from the back.
#Why it fits: The input is sorted, so the largest absolute value must be at one of the two ends. Comparing the ends lets me place the largest square next.
#- Alternatives I considered: Square every number and sort, which is simpler but takes O(n log n) time.
#- I'm going with: Two pointers because they use the sorted input to produce the answer in O(n) time.
#- Trade off: I need a separate result array, so the output takes O(n) space. Filling from the back avoids reversing it afterward.
#4. Edge cases
#All negative [-5,-3,-1] -> the squares come out reversed, the two pointers handle it.
#All non-negative -> the squares are already sorted, r always wins.
#Single element -> its square. Zeros are fine.

#PSEUDOCODE
# FUNCTION sortedSquares(nums):
#     l = 0, r = len(nums) - 1, i = len(nums) - 1                 # i = the slot in the result where the biggest remaining square goes
#     result = array of len(nums)
#     WHILE l <= r:                                               # l == r is the last element, it still needs a slot
#         IF abs(nums[l]) > abs(nums[r]):                         # the left end is bigger in size
#             result[i] = nums[l] ** 2, l += 1                    # place its square at the back, move l inward
#         ELSE:
#             result[i] = nums[r] ** 2, r -= 1                    # the right end is bigger (or equal), place it, move r inward
#         i -= 1                                                  # that slot is filled, move left
#     RETURN result

#1st solution- Opposite Direction Two Pointers (fill from the back)
from typing import List
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n) for the output
        l, r, i = 0, len(nums) - 1, len(nums) - 1 # tuple unpacking- the items need to match the # of variables
        arr = nums.copy() #copy of the array, same length, which we will overwrite from right to left
        while l <= r:
            if abs(nums[l]) > abs(nums[r]): #if the left is BIGGER (in size) than the right we place it at the back
                arr[i] = nums[l] ** 2
                l += 1
            else:
                arr[i] = nums[r] ** 2 #if the right is bigger or equal we place it at the back
                r -= 1
            i -= 1 # Move one position left in arr
        return arr
        #else instead of another if statement, because it's convention and the two branches are exactly "left bigger" vs "not"
        #arr = [0] * len(nums) also works: preallocate placeholders so we can fill from right to left

# 1st Solution Logic:
# The biggest square is at one of the two ENDS (the most negative or the most positive number).
# Use two pointers: l at the start, r at the end, and i = the last slot of the result.
# Compare abs(nums[l]) and abs(nums[r]). Put the bigger one's square at slot i, move that pointer inward, and move i left.
# Loop while l <= r so the last element still gets placed. Everything right of i is already the biggest squares, sorted.
# Tracing [-4,-1,0,3,10]: 100, then 16, then 9, then 1, then 0 -> [0,1,9,16,100].

#- Time: O(n)  every element is placed once.
#- Space: O(n)  the output array.

# 1st Solution Follow ups:
# Q: Why fill from the back and not the front?
# A: The biggest square is easy to find (it's at one of the ends), the smallest isn't. Filling from the back means we never have to reverse.
#
# Potential interview follow up- Can you build it from smallest to largest instead?
# Yes. Find where the negatives end, then use two pointers going OUTWARD from there, always taking the smaller square. It's a merge of two sorted lists.
from typing import List
class Solution:
    def sortedSquaresOutward(self, nums: List[int]) -> List[int]:
        # Time: O(n), Space: O(n)
        r = 0
        while r < len(nums) and nums[r] < 0:  #r = the first non-negative number
            r += 1
        l = r - 1  #l = the last negative number
        res = []
        while l >= 0 and r < len(nums):  #two sorted lists of squares: the negatives going left, the non-negatives going right
            if nums[l] ** 2 < nums[r] ** 2:
                res.append(nums[l] ** 2)
                l -= 1
            else:
                res.append(nums[r] ** 2)
                r += 1
        while l >= 0:  #leftovers from whichever side isn't used up
            res.append(nums[l] ** 2)
            l -= 1
        while r < len(nums):
            res.append(nums[r] ** 2)
            r += 1
        return res

#2nd Solution- Square Then Sort
from typing import List
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # Time: O(n log n), Space: O(1) extra (or O(n) in Python's sort)
        #intuition is iterating through the array squaring it, then using the built in sort
        for i in range(len(nums)): #loop through every index
            nums[i] = nums[i] ** 2 #square the current element
        nums.sort() #sorts in ascending order, modifying nums in place
        return nums
        #sorted(nums) would return a new list instead, nums.sort(reverse=True) sorts descending

# 2nd Solution Logic:
# Square every number. Negatives become positive, so the order is broken.
# Call sort() to put the squares back in ascending order.

#- Time: O(n log n)  the sort dominates.
#- Space: O(1)  we overwrite nums, though Python's sort may use O(n) internally.

# 2nd Solution Follow ups:
# Q: Why bother with two pointers if sorting works?
# A: It's O(n) instead of O(n log n). The sorted input tells us where the biggest values are, and sorting throws that away.

======================================================================================================
#5. Reverse Words in a String (LC 151)
# ======================================================================================================
#https://www.youtube.com/watch?v=-ggUxN7bFjU

#1. Restate the problem
#"So we're given a string of words with maybe extra spaces, and we need to return the words in reverse order, joined with a single space between
# them, with no leading or trailing spaces."

#2. Clarifying questions
#Is the input a mutable char array or an immutable string? (That decides whether a true O(1) space solution is even possible.)
#Is it ok to use split(), or do you want me to parse the words by hand? (split makes it a one liner.)
#Do I need to keep punctuation attached to its word? (A word is anything between spaces, so "end." stays together.)

#3. Strategy/method, trade offs (all are T: O(N)  S: O(N) btw!)
#Pattern: Same direction scan through the string, extracting each word; use a structure to build the words in reverse order.
#Why it fits: The words need to appear in reverse order, so I can either reverse the collected words afterward or add each new word to the front as I scan.
# METHOD 1 — Split + Reverse (Built-in Methods)
# Easiest approach: Split the string into individual words, reverse the list using the built-in reverse() method, and join the words back together.
# Trade-off: Short and readable, but it uses an additional reversal step.
# METHOD 2 — List + Append + Reverse
# Parse out each word, append it to the end of a list, and reverse the list at the end.
# Trade-off: Gives me control over parsing, but still needs an additional iteration to reverse the list.
#- I'm going with: METHOD 3 — Deque + appendleft(). It puts each word at the front as I find it, so the words are already in reverse order when the scan finishes.
#- Trade off: All three approaches use O(N) space for the words/output. Deque avoids a separate reversal step, but is less familiar than split() and list.reverse().
#4. Edge cases
#Leading and trailing spaces "  hello world  " -> the result has none.
#Multiple spaces between words "a   b" -> exactly one space in the result.
#Single word -> the same word. A string that's only spaces -> empty string.


# 1ST SOLUTION — SPLIT JOIN METHOD

class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()               # Split string into individual words (removes extra spaces)
        words.reverse()                # Reverse the order of the words
        return " ".join(words)          # Join words with single spaces

# T: O(N) S: O(N)


# 2ND SOLUTION — STRING BUILDER METHOD
# Same direction two-pointer approach -to move (left to right) through the string

# PSEUDOCODE

FUNCTION reverseWords(s):

    Create stringbuilder = deque()  # Storing our result, our words in reverse order
    # double-ended que- a strcture that allows you you add/remove elements in constant time to both front/ back 

    start = 0 #initialize first pointer: starting index, beginning of word 
    i = 0 #second pointer: counter index, moves rightward to find end of the word

    WHILE i < length of s: #while we have not reached the end of the string
        IF s[i] is not a space: #find the start of a word
            start = i #save word's starting index

            WHILE i < length of s AND s[i] is not a space: #Continue until reaching a space(before it) or end of the string
                i += 1 #find the end of the word

            Add s[start:i] to LEFT of deque #next, we extract the word from starting index up to excluding index i
            #appendleft() we use to AVOID EXTRA STEP REVERSING AT THE END! bc it store in reverse order 
            #it adds to beginning of the deque: ["world", "hello"]
            #append() adds to the right (end) of the deque: ["world", "hello"]
            #we must pair it with .reverse() at end which requires O(N) so more time  
        i += 1  #we can skip the space and move forward

    RETURN our stringbuilder: the words joined with single spaces in between #" ".join(string_builder)


# TYPED CODE

class Solution:
    def reverseWords(self, s: str) -> str:
        string_builder = collections.deque() #append to the left in constant time, so input will be in current order, and not need to reverse, saving one iteration
        #find all words in our string- identify start point continue right till hit white space, everything until that will be our word
        #in python, string slicing, the end is not inclusive so itll get the entire string there
        start = 0
        i = 0 #pointer

        while i < len(s): #while we havent reached end of string
            if s[i] != " ": #and is not at a space, we can store our start index
                start = i

                while i < len(s) and s[i] != " ": #parse out entire string; moving pointer forward until hit a space or the end
                    i += 1

                string_builder.appendleft(s[start:i]) #extract the word from start up to, but not including, i

            i += 1  # move to the next character

        return " ".join(string_builder) #join the words with a single space between them and return the result

# RECAP (brief) or just read above-

# 1) Traverse the string from left to right and parse out each word.
# 2) Store each word in a deque using appendleft() to store in reverse order
# 3) Join the words using join method, empty string seperator, to separate them up w spaces
# 4) Return the final reversed string

# T: O(N) left to right thru string no going left to right thru string
# S: O(N)  length of words in string, worst case in no white spaces bc we need to store every single word


# DIFFERENCE IN SPLIT VS DEQUE APPROACHES

# split handles the parsing automatically, then reverse list VS deque you manually parse each word, use appendleft() 
# to build the reversed order immediately.


# POTENTIAL INTERVIEW FOLLOW-UP
# Can you solve this problem using less extra space, without a deque?

# Yes. I can convert the string into a array using chars = list(s), and modify in place which would give me O(1) space 
# which avoids creating a new array, or using a deque (which creates a new container). I'd use chars.reverse() to 
# reverse entire string, and then reverse again each individual word TO restore the Letter Order + clean 
# up the spacing.


HERE IS THE METHOD 2 — List + Append + Reverse

class Solution:
    def reverseWordsInPlace(self, s: str) -> str:
        # Time: O(n), Space: O(1) extra beyond the char array
        chars = list(s)  #a mutable copy, so we can edit in place
        n = len(chars)
        def reverse(l, r):  #reverse chars[l..r] with opposite direction two pointers
            while l < r:
                chars[l], chars[r] = chars[r], chars[l]
                l += 1
                r -= 1
        reverse(0, n - 1)  #step 1: reverse the whole thing, the words are now in the right order but each one is backwards
        write = 0  #where the next character is written, this also compacts away the extra spaces
        i = 0
        while i < n:
            if chars[i] != " ":  #found the start of a word
                if write != 0:  #not the first word, so put a single space before it
                    chars[write] = " "
                    write += 1
                start = write  #where this word begins in the output
                while i < n and chars[i] != " ":  #copy the word over
                    chars[write] = chars[i]
                    write += 1
                    i += 1
                reverse(start, write - 1)  #step 2: reverse this word back so its letters are in order
            else:
                i += 1  #skip a space
        return "".join(chars[:write])  #everything past write is leftover junk

#2nd solution logic-
# 1) Traverse the string and parse out each word.
# 2) Append each word to the end of a list.
# 3) Reverse the list to put the words in reverse order.
# 4) Join the words using single spaces and return the final string.

# T: O(N)  S: O(N)

#344 Reverse String 

#1. Restate the problem
#"So we're given an array of characters, and we need to reverse the order of the characters by modifying the 
# original array."

#2. Clarifying questions
#Should I treat letters and numbers the same way, or is there alphanumeric or special character rule i should account for?
#Im nodifying in place so it must modify the original array right are copies aren't allowed right?

#3. Strategy/method, trade offs
#Pattern: Opposite direction two pointers, swapping the characters in place.
#Why it fits: Reversing means the first and last characters trade places, then the next pair moves inward.
#- Alternatives I considered: Recursion with a helper that swaps the outer pair and calls itself on the inside.
#- I'm going with: Iterative two pointers because it modifies the original array directly with O(1) extra space.
#- Trade off: Recursion is also O(n) time, but uses O(n) call-stack space. The iterative version needs only the two indexes.
#4. Edge cases
#I'd also consider a few edge cases(from the examples): odd-length array like hello leaves the middle l character in place, 
#and an even-length array swaps every pair. also a single character requires no swaps.  So our code needs to accomodate that.

#1st solution- Two Pointers Method
class Solution:
    def reverseString(self, s: list[str]) -> None:
        # Time: O(n), Space: O(1)
        l = 0 #We're just storing those index positions in variables
        r = len(s)- 1 # two pointers, left will be index 0 , right is last index which is excluded so define as len(s) - 1
        while l < r : # stops when the two pointers meet or cross
            s[l], s[r] = s[r], s[l] #swap the two pointers, reassign two variables stimutaenously
            l += 1 #increment left point,
            r -= 1  #decrement right pointer
            #no return statement needed when you're modifying object in place.
    
# 1st Solution Logic: 
# Use two pointers: left starts at index 0, right at the last index.
# Swap the first and last characters, then move both pointers toward the center.
# Left pointer increments by 1; right pointer decrements by 1.
# Continue until the pointers meet or cross.
# The middle character (if odd length) stays in place.

#- Time: O(n)   Each swap handles 2 characters, so n characters require about n/2 operation so O(n/2) but drop constants → O(n).
#- Space: O(1)  Only two pointer variables (l and r); modify the original array in place.

#2nd Solution- Another way, that WOULD NOT achieve the constraint of O(1) extra space, but it would solve it is
#Recursion Method with a Helper Function 
    class Solution:
        def reverseString(self, s: list[str]) -> None:
            #Time : O(n), Space: O(n)
            def reverse(l,r): #reverse() is a helper function (function defined inside main function)
                if l<r: #base case, when l < r becomes false, the function stops
                    s[l], s[r] = s[r], s[l]
                    reverse(l + 1, r - 1) #calls the same helper function again, making it recursive
        reverse(0, len(s) - 1) #inital call to start the recursion

#2nd Solution Logic: w the recursion
# 1) Define a helper function reverse(l, r) that takes the left and right indexes.
# 2) Base case: Stop when l >= r (pointers meet or cross).
# 3) Swap s[l] and s[r].
# 4) Recursively call reverse(l + 1, r - 1) to move inward and reverse the remaining characters.
# 5) Start with reverse(0, len(s) - 1).

# The recursive solution is less space-efficient because each recursive call uses space on the call stack.
# Space: iterative is o(1) vs recursive is O(n)


# =============================================================================
#283 Move Zeroes
# =============================================================================

#1. Restate the problem
#"So basically I've got a list of numbers, and I need to push every zero to the back while the other numbers
# keep the order they were already in. And I have to do it right on that same list, not by building a new one."

#2. Clarifying questions
#Can I assume the array can be empty or have one element? 
#Are there constraints on extra space, or must it be O(1)? Im assuming no copying the array.

#3. Strategy/method, trade offs
#Pattern: Same direction two pointers (slow and fast), where slow marks the next position for a non-zero.
#Why it fits: Fast scans every element, while slow tracks the front section where non-zero values belong. Swapping keeps their original order and moves zeros back.
#- Alternatives I considered: Build a new list of non-zero values and then add the zeros, but that costs O(n) extra space.
#- I'm going with: In-place slow and fast pointers because the problem asks me to modify the same array and this uses O(1) extra space.
#- Trade off: I modify the input array. Some swaps are with the same index, which is harmless but still part of the simple one-pass approach.
#4. Edge cases
#All zeros [0,0,0] -> nothing changes. No zeros [1,2,3] -> swaps happen with itself, still fine.
#Single element -> nothing to do.

#1st solution- Two Pointers Method
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        # Time: O(n), Space: O(1)
        slow = 0 #slow pointer: where the next non-zero should go
        for fast in range(len(nums)): #fast pointer: scans every element once
            if nums[fast] != 0: #found a non-zero
                nums[slow], nums[fast] = nums[fast], nums[slow] #swap it into the slow spot (if slow == fast it swaps w/ itself, harmless)
                slow += 1 #next non-zero goes one spot to the right
        #no return statement needed, we modify nums in place

# 1st Solution Logic:
# Everything LEFT of slow is already the non-zero elements in their original order.
# Everything between slow and fast is zeros (they got skipped over).
# Each time fast finds a non-zero, swapping puts it at slow and pushes a zero toward the right.

#- Time: O(n)  fast visits each element once.
#- Space: O(1) only two index variables.


# =============================================================================
#27 Remove Element
# =============================================================================

#1. Restate the problem + claryfying question
"Just to make sure I understand, I'm given an integer array and a target number, and I need to clear out every copy of that number by moving the
# leftover numbers to the front of the list. Then I give back how many numbers I kept. I don't need to worry about anything beyond that count. Is that correct?"


#3. Strategy/method, trade offs
#Pattern: Same direction two pointers (slow and fast), where slow marks the next position for a value to keep.
#Why it fits: Fast checks every element, and slow only advances when fast finds a value that is not val. This packs the keepers at the front.
#- Alternatives I considered: Build a separate list of values that are not val, but that uses O(n) extra space.
#- I'm going with: Overwrite at slow because the problem only checks the first k elements, so I don't need to preserve the values after k.
#- Trade off: The original array is changed, and the leftover values after k are not meaningful. The scan is O(n) time and O(1) extra space.
#4. Edge cases
#Empty array -> return 0. Every element equals val [3,3,3], val = 3 -> return 0, slow never moves.
#No element equals val [1,2,3], val = 4 -> every element gets copied onto itself, return len(nums).
#Single element -> return 0 if it equals val, otherwise 1.

#1st solution- Two Pointers Method
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # Time: O(n), Space: O(1)
        slow = 0 #slow pointer: next slot for a keeper, also becomes the count k
        for fast in range(len(nums)): #fast pointer: scans every element once
            if nums[fast] != val: #found a keeper (not val)
                nums[slow] = nums[fast] #overwrite the slow spot with it (if slow == fast it copies onto itself, harmless)
                slow += 1 #next keeper goes one spot to the right
        return slow #unlike Move Zeroes we DO return: slow = k, the number of elements that are not val

# 1st Solution Logic:
# Everything LEFT of slow is already the keepers (non-val), packed at the front in their original order.
# Everything between slow and fast is leftover values we don't care about (skipped vals or already-copied keepers).
# Each time fast finds a non-val, it gets copied to slow's spot. Elements equal to val are just skipped,
# so they get overwritten later or end up past index k, where we don't care.
# When fast reaches the end, slow = k.

#- Time: O(n)  fast visits each element once.
#- Space: O(1) only two index variables, nums is modified in place.


# =============================================================================
#88 Merge Sorted Array
# =============================================================================

#1. Restate the problem
#"So we're given two sorted arrays, nums1 with m elements followed by n empty slots and nums2 with n elements,
# and we need to merge nums2 into nums1 so that nums1 ends up as one sorted array, in place."

#2. Clarifying questions
#Is extra space allowed, or does this have to be O(1)? (That decides between copying nums1 and filling from the back.)
#Since 0 can be a real value too, can I rely on m and n to know where nums1's real data ends, instead of the zeros?

#3. Strategy/method, trade offs
#Pattern: Three pointers for merging two sorted arrays in place, filling from the back.
#Why it fits: The largest remaining value belongs at the last open slot. Filling from the back avoids overwriting nums1 values that I have not merged yet.
#- Alternatives I considered: Copy nums1's real elements and merge from the front (O(m) extra space), or append nums2 and sort (O((m + n) log(m + n))).
#- I'm going with: Three pointers i, j, and k from the back because both arrays are already sorted and I can merge in O(m + n) time and O(1) extra space.
#- Trade off: The pointer boundaries need care, especially when nums1 runs out. I only need to loop while j >= 0 because leftover nums1 values are already in place.
#4. Edge cases
#n == 0 (nums2 empty) -> the loop never runs, nums1 is already the answer.
#m == 0 (nums1 has no real elements) -> i = -1, so the i >= 0 check fails every time and nums2 gets copied in.
#All of nums2 is bigger [1,2,3,0,0,0] + [4,5,6] -> nums2 fills the back, nums1's elements never move.
#All of nums2 is smaller [4,5,6,0,0,0] + [1,2,3] -> nums1's elements shift right first, then nums2 fills the front.
#Equal values -> the else branch takes nums2's value, which is fine since equal values are interchangeable.

#PSEUDOCODE
#FUNCTION merge(nums1, m, nums2, n):
#
#    i = m - 1  #pointer at last real element of nums1
#    j = n - 1  #pointer at last element of nums2
#    k = m + n - 1  #pointer at the last slot of nums1, where the biggest remaining value goes
#
#  while j still has elements:   #while nums2 still has elements, loops, the rest of nums1 is already in place
#    if i still has elements and nums1[i] > nums2[j]:  #nums1's element is bigger
#        nums1[k] = nums1[i], i -=1
#    else:  #nums2's element is bigger/equal, or nums1 ran out
#        nums1[k] = nums2[j], j -=1
#   k-=1  #that slot is filled
#
#  no return, nums1 is modified in place



#1st solution- Three Pointers Method (filling from the back)
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        # Time: O(m + n), Space: O(1)
        i = m - 1 #pointer at the last REAL element in nums1 (skips the empty slots)
        j = n - 1 #pointer at the last element in nums2
        k = m + n - 1 #pointer at the last slot in nums1, where the largest remaining value goes

        while j >= 0: #stop when nums2 is used up; leftover nums1 elements are already in the right place
            if i >= 0 and nums1[i] > nums2[j]: #nums1 still has elements AND its element is bigger
                nums1[k] = nums1[i] #place nums1's element at the back
                i -= 1 #nums1's pointer moves left
            else: #nums2's is bigger/equal OR nums1 has no elements left (i < 0)
                nums1[k] = nums2[j] #place nums2's element at the back
                j -= 1 #nums2's pointer moves left
            k -= 1 #slot k is filled either way, move left
        #no return statement needed, we modify nums1 in place

# 1st Solution Logic:
# Everything to the RIGHT of k is already the largest values in sorted order (final position).
# Filling from the back means we never overwrite a nums1 element we still need, because k = i + j + 1,
# so k stays ahead of i for as long as nums2 has elements left.
# We only loop while j >= 0: once nums2 is used up, the remaining nums1 elements are already in place.
# Tracing nums1 = [1,2,3,0,0,0], nums2 = [2,5,6]: 6 goes to the back, then 5, then nums1's 3, then nums2's 2,
# and the leftover 1,2 in nums1 are already correct -> [1,2,2,3,5,6].

#- Time: O(m + n)  each step moves one pointer left, and each element is placed exactly once.
#- Space: O(1)  merging happens inside nums1, only three index variables.


# =============================================================================
#21 Merge Two Sorted Lists
# =============================================================================

#1. Restate the problem
#"So we're given the heads of two sorted linked lists, and we need to merge them into one sorted linked list
# by splicing their nodes together, and return the head of the merged list."

#2. Clarifying questions
#When both lists have an equal value, does it matter which node comes first (stable merge), or are they interchangeable?
#Is recursion fine, or do you prefer iterative so there's no call-stack space?

#3. Strategy/method, trade offs
#Pattern: Two pointers, one for each linked list, plus a dummy node and a tail pointer to build the merged list.
#Why it fits: Both lists are already sorted, so choosing the smaller current node each time keeps the result sorted.
#- Alternatives I considered: Recursion, which also works but uses O(n + m) call-stack space.
#- I'm going with: The iterative dummy + tail approach because it avoids a special case for the first node and reuses the existing nodes.
#- Trade off: I need to keep track of the dummy and tail pointers, but the merge takes O(n + m) time and O(1) extra space.
#4. Edge cases
#Both empty -> return None. One empty -> return the other list. Equal values -> either one first is fine.

#PSEUDOCODE
#
#FUNCTION mergeTwoLists(list1, list2):
#    dummy = new node  #placeholder so the first real node isn't a special case
#    tail = dummy  #tail always points at the last node of the merged list
#
#    while list1 and list2:  #while both lists have nodes, loops
#        if list1.val <= list2.val:  #list1's node is smaller
#            tail.next = list1, list1 forward  #attach the smaller node, move that list forward list = list.next
#        else:  #list2's node is smaller
#            tail.next = list2, list2 forward  #attach the smaller node, move that list forward
#        tail forward #move tail onto the node we just attached
#
#    tail.next = whichever list has nodes left  #at most one does, it's already sorted so attach it whole
#
#    return dummy.next  #skip the dummy placeholder



class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Time: O(n + m), Space: O(1)
        dummy = ListNode() #placeholder node, its .next will be the real head
        tail = dummy #tail = last node of the merged list so far

        while list1 and list2: #both lists still have nodes
            if list1.val <= list2.val:
                tail.next = list1 #attach the smaller node
                list1 = list1.next #advance that list
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next #move tail forward to the node we just added

        tail.next = list1 or list2 #attach whichever list still has nodes (the other is None)
        return dummy.next #real head is right after the dummy

# Solution Logic:
# The dummy node removes the "is the result empty yet?" check.
# Each step we pick the smaller current node, so the merged list stays sorted.
# Leftover nodes are already sorted, so we attach them in one step.

#- Time: O(n + m)  each node is visited once.
#- Space: O(1)  we reuse the existing nodes, only dummy + tail are extra.


# =============================================================================
#1768 Merge Strings Alternately
# =============================================================================

#1. Restate the problem
#"So we're given two strings, word1 and word2, and we need to merge them by adding letters in alternating order,
# starting with word1. If one string is longer, we add its extra letters to the end, then return the merged string."

#2. Clarifying questions
#Is it okay to use built-ins like zip_longest, or do you want the pointers written out by hand?
#Can I assume both inputs are valid strings, or should I handle None?

#3. Strategy/method, trade offs
#Pattern: Same direction two pointers, one for each string, with a result list.
#Why it fits: Each step needs one character from word1 followed by one from word2, so the two indexes advance together until one string ends.
#- Alternatives I considered: One loop up to max(len(word1), len(word2)) with bounds checks, or itertools.zip_longest().
#- I'm going with: Two pointers + append() + leftover slices because I avoid bounds checks on every iteration and can add the remaining part in one step.
#- Trade off: The result list and output string use O(n + m) space. I use a list and join() instead of repeated string concatenation because strings are immutable.
#4. Edge cases
#Same length "abc", "pqr" -> "apbqcr" (pure alternation, both slices at the end are empty).
#word1 shorter "ab", "pqrs" -> "apbq" + leftover "rs" -> "apbqrs".
#word2 shorter "abcd", "pq" -> "apbq" + leftover "cd" -> "apbqcd".
#One empty "", "xyz" -> the loop never runs, the slices add all of "xyz". Both empty -> "".

#PSEUDOCODE
#FUNCTION mergeAlternately(word1, word2):
#
#    result = []  #list of characters/pieces, joined at the end
#    i = 0  #pointer for word1
#    j = 0  #pointer for word2
#
#    WHILE i < length of word1 AND j < length of word2:  #both still have letters
#        Add word1[i] to result
#        Add word2[j] to result
#        i += 1
#        j += 1
#
#    Add word1[i:] to result  #leftover of word1 (empty string if none)
#    Add word2[j:] to result  #leftover of word2 (empty string if none)
#
#    RETURN result joined into one string

#1st solution- Two Pointers Method (one pointer per word)
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        # Time: O(n + m), Space: O(n + m)
        res = [] #list of characters/pieces, joined at the end (faster than += on a string)
        i = j = 0 #i = pointer for word1, j = pointer for word2, both start at the front

        while i < len(word1) and j < len(word2): #while both words still have letters, loops
            res.append(word1[i]) #word1 goes first
            i += 1 #move word1's pointer forward
            res.append(word2[j]) #then word2
            j += 1 #move word2's pointer forward

        res.append(word1[i:]) #leftover of word1, empty string if it was used up
        res.append(word2[j:]) #leftover of word2, only one of these two has anything

        return "".join(res) #glue all the pieces into the final string


# 1st Solution Logic:
# The while loop handles the alternating part and stops as soon as the SHORTER word runs out.
# At that point one pointer is at the end of its word, so its slice is "" (adds nothing),
# and the other slice grabs the entire leftover of the longer word in one step.
# Tracing "ab", "pqrs": a, p, b, q -> loop ends (i = 2) -> word1[2:] = "" and word2[2:] = "rs" -> "apbqrs".

#- Time: O(n + m)  every character is visited or sliced once, and join is linear.
#- Space: O(n + m)  the output string holds all characters (the list of pieces is the same size).



=============================================================================
#28 Find the Index of the First Occurrence in a String
# =============================================================================

#1. Restate the problem
#"So we're given two strings, haystack and needle, and I need to return the index where needle first shows up
# inside haystack, or -1 if it never appears."

#2. Clarifying questions
#Are built-ins like haystack.find(needle) or slicing allowed, or do you want the matching written out by hand?
#Should I expect big inputs where an O(n * m) approach could be too slow, or is a simple approach fine to start with?
#Should I trust the input types, or defensively handle None?

#3. Strategy/method, trade offs
#Pattern: Fixed-size sliding window over haystack, comparing each window with needle.
#Why it fits: Every possible match must start at an index where needle still fits, so I check each window of length len(needle).
#- Alternatives I considered: A manual character-by-character comparison avoids making a slice, while KMP guarantees O(n + m) time.
#- I'm going with: The straightforward window comparison because it is easy to explain and implement for typical input sizes.
#- Trade off: The worst-case time is O(n * m), and slicing creates a temporary O(m) string. KMP is faster on large or adversarial inputs but needs a prefix table and more complex logic.
#4. Edge cases
#needle longer than haystack -> range is empty, return -1.
#needle == haystack -> match at index 0.
#Match at the very end "sadbutsad", "sad" -> i = 6 must be included in the range, so +1 on the bound.
#Partial matches that fail "aaab", "aab" -> window "aaa" fails, window "aab" at i = 1 matches.

#1st solution- Sliding Window (compare slices)
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Time: O(n * m), Space: O(m) for the slice (O(1) if compared char by char)
        n, m = len(haystack), len(needle) #store lengths so we don't recompute them
        for i in range(n - m + 1): #i = window start, last valid start is n - m, +1 because range excludes the end
            if haystack[i:i + m] == needle: #window of length m equals needle
                return i #first match, so return immediately
        return -1 #never matched

# 1st Solution Logic:
# Every possible starting index is checked left to right, so the first match we hit is the earliest one.
# If needle is longer than haystack, n - m + 1 <= 0, the loop never runs and we fall through to -1.
# Tracing "hello", "ll": n = 5, m = 2 -> i = 0 "he", i = 1 "el", i = 2 "ll" -> return 2.

#- Time: O(n * m)  up to n - m + 1 windows, each compare costs up to m.
#- Space: O(m)  the slice is a temporary copy; no other extra structures.


#2nd solution- In case slicing isn't allowed: compare char by char with an inner pointer (same time, true O(1) space)
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        # Time: O(n * m), Space: O(1)
        n, m = len(haystack), len(needle)
        for i in range(n - m + 1): #i = window start in haystack
            j = 0 #j = pointer inside needle
            while j < m and haystack[i + j] == needle[j]: #keep going while the characters match
                j += 1 #both pointers move forward together (i + j in haystack, j in needle)
            if j == m: #j walked all the way through needle, so the whole needle matched
                return i
        return -1

# 2nd Solution Logic:
# Same idea as the 1st, but instead of making a slice we compare one character at a time and stop at the first mismatch.
# That avoids the O(m) temporary copy, and on mismatches it usually bails out early.
# Worst case is still O(n * m), e.g. haystack "aaaaaa", needle "aaab".
# (One-liner if built-ins are allowed: return haystack.find(needle))

#- Time: O(n * m)  worst case, every window matches almost all the way.
#- Space: O(1)  only i and j.


=============================================================================
#16 3Sum Closest
# =============================================================================

#1. Restate the problem
#"So we're given an integer array and a target, and we need to find three numbers whose sum is as close to the
# target as possible, and return that sum, not the numbers themselves."

#2. Clarifying questions
#Is it okay to sort nums in place, or should the caller's array stay untouched? (Leaving it alone costs an O(n) copy.)
#Roughly how large can the array get? That decides whether O(n^2) is needed or O(n^3) brute force is fine.
#Do the three numbers have to come from three different positions, even if the values repeat?

#3. Strategy/method, trade offs
#Sort first, then fix one number with i and use two pointers l and r on the rest of the array.
#Why it fits: Once the array is sorted, moving l right makes the sum larger and moving r left makes it smaller, so I can adjust the sum without checking every triplet.
#- Alternatives I considered: Brute force with three nested loops, which is simpler but O(n^3).
#- I'm going with: Sorting + two pointers because it reduces the search to O(n^2), with the sort costing O(n log n).
#- Trade off: Sorting reorders the input, and the solution is still quadratic. The pointer movement depends on the array being sorted.
#4. Edge cases
#Exactly 3 numbers -> the only possible sum is the answer.
#Exact match exists -> return the target immediately.
#All negatives or all positives -> still works, sorting + pointers don't depend on signs.
#Duplicates -> don't affect correctness here, since we only need the closest sum, not unique triplets.

#Pseudo code:
#FUNCTION threeSumClosest(nums, target)
#
#    SORT nums #sorted order is what tells the pointers which direction to move
#    closest = nums[0] + nums[1] + nums[2] #starting guess, any real triplet sum works so we have something to compare against
#
#    # Fix one number at a time, then squeeze two pointers on the rest of the array
#    FOR i FROM 0 TO length of nums - 3 DO #i = the fixed number, leave room for l and r after it
#        l = i + 1 #left pointer starts right after i
#        r = length of nums - 1 #right pointer starts at the last index
#
#        WHILE l < r DO #stop when the pointers meet
#            total = nums[i] + nums[l] + nums[r] #current triplet sum
#
#            # Exact hit: the distance can't get smaller than 0, so we're done
#            IF total == target THEN
#                RETURN total #return the exact match
#
#            # Is this sum closer to target than the best one so far?
#            IF ABS(total - target) < ABS(closest - target) THEN
#                closest = total #save it as the new best
#
#            # Move a pointer so the next sum lands closer to target
#            IF total < target THEN #sum is too small
#                l = l + 1 #move left pointer right to get a bigger number
#            ELSE #sum is too big
#                r = r - 1 #move right pointer left to get a smaller number
#  #EX: sorted [-4,-1,1,2], target 1: i = 0 gives -4 + -1 + 2 = -3 then -4 + 1 + 2 = -1, i = 1 gives -1 + 1 + 2 = 2 (distance 1) -> closest = 2
#
#    RETURN closest #best sum seen across all the triplets we checked

#1st solution- Sort + Two Pointers
class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        # Time: O(n^2), Space: O(1) extra (O(n) or O(log n) depending on the sort)
        nums.sort() #sorted order is what lets pointers decide which direction to move
        closest = nums[0] + nums[1] + nums[2] #starting guess, any real triplet sum works

        for i in range(len(nums) - 2): #i = fixed number, leave room for l and r after it
            l, r = i + 1, len(nums) - 1 #two pointers on the rest of the array

            while l < r: #pointers haven't met yet
                total = nums[i] + nums[l] + nums[r] #current triplet sum

                if total == target: #exact hit, can't do better
                    return total

                if abs(total - target) < abs(closest - target): #this sum is closer than the best so far
                    closest = total #update the best

                if total < target: #sum too small
                    l += 1 #bigger number on the left
                else: #sum too big
                    r -= 1 #smaller number on the right

        return closest #best sum seen across all triplets we checked

# 1st Solution Logic:
# Sorting means that moving l right can only increase the sum and moving r left can only decrease it.
# So for each fixed i, the pointers walk toward the target instead of trying every pair.
# We never need to compare unique triplets, only distances, so no duplicate skipping is needed.
# Tracing [-1,2,1,-4], target 1: sorted [-4,-1,1,2]. i = 0: -4 + -1 + 2 = -3, then -4 + 1 + 2 = -1.
# i = 1: -1 + 1 + 2 = 2 -> distance 1, closest = 2.

#- Time: O(n^2)  sort is O(n log n), then n iterations of i, each with an O(n) two-pointer pass.
#- Space: O(1)  only a few variables beyond the sort.


#2nd solution- Brute Force (three nested loops), the fallback if they want to see the baseline first
class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        # Time: O(n^3), Space: O(1)
        closest = nums[0] + nums[1] + nums[2] #starting guess
        for i in range(len(nums) - 2): #first number
            for j in range(i + 1, len(nums) - 1): #second number, always after i
                for k in range(j + 1, len(nums)): #third number, always after j
                    total = nums[i] + nums[j] + nums[k]
                    if abs(total - target) < abs(closest - target): #closer than the best so far
                        closest = total
        return closest

# 2nd Solution Logic:
# Try every possible set of three different indexes and keep the sum closest to target.
# Correct and simple, but too slow for large inputs, which is why sorting + two pointers is the better answer.
# Starting j after i and k after j means each triplet is checked once.

#- Time: O(n^3)  three nested loops over the array.
#- Space: O(1)  no sorting, only the closest variable.

=============================================================================
#15 3Sum
# =============================================================================

#1. Restate the problem
#"So we're given an integer array, and we need to return all the unique triplets that add up to zero.
# The triplets can't repeat, even if the same values show up at different indexes."

#2. Clarifying questions
#Is it okay to sort the array in place, since we return values and not indexes?
#Is extra space allowed (like a hash set), or should I aim for O(1) extra space?
#If the array has a lot of repeated values, should I worry about performance there, or is it enough that the output has no repeated triplets?

#3. Strategy/method, trade offs
#Sort, then fix one number with i and use two pointers l and r to find pairs that sum to -nums[i].
#Why it fits: Sorting lets the two pointers move based on whether the sum is too small or too large, and puts duplicates next to each other so I can skip them.
#- Alternatives I considered: A hash set per i gives O(n^2) time but uses O(n) extra space and makes duplicate handling less direct. Three nested loops are O(n^3).
#- I'm going with: Sorting + two pointers because it gives O(n^2) time and O(1) extra space, apart from the sort.
#- Trade off: Sorting changes the input order, and I need to skip repeated i and l values carefully to avoid duplicate triplets.
#4. Edge cases
#Fewer than 3 elements -> loop never runs, return [].
#All zeros [0,0,0,0] -> exactly one triplet [0,0,0], not four, so duplicate skipping matters.
#nums[i] > 0 -> sorted, so every number after it is positive too, no triplet can sum to 0, we can break early.
#No valid triplet [1,2,3] -> return [].

#1st solution- Sort + Two Pointers
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n^2), Space: O(1) extra, not counting the output (O(n) or O(log n) for the sort)
        nums.sort() #sorting lets us use pointers and puts duplicates side by side
        res = [] #all unique triplets go here

        for i in range(len(nums) - 2): #i = fixed number, need two more after it
            if nums[i] > 0: #smallest number is positive, so the sum can never be 0
                break
            if i > 0 and nums[i] == nums[i - 1]: #same fixed value as the previous i, skip to avoid duplicate triplets
                continue

            l, r = i + 1, len(nums) - 1 #two pointers on the rest of the array
            while l < r: #pointers haven't met yet
                total = nums[i] + nums[l] + nums[r]

                if total < 0: #too small
                    l += 1 #bigger value on the left
                elif total > 0: #too big
                    r -= 1 #smaller value on the right
                else: #total == 0, found one
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1 #move both inward to look for the next pair
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]: #skip repeated left values so we don't re-add the same triplet
                        l += 1

        return res

# 1st Solution Logic:
# Fixing i turns the problem into Two Sum on a sorted array: find l, r with nums[l] + nums[r] == -nums[i].
# Duplicate control happens in two places: skipping a repeated i, and skipping a repeated l after a match.
# We only need to skip l after a match; r takes care of itself, because once l moves to a new value
# the sum changes and r adjusts on the next iterations.
# Tracing [-1,0,1,2,-1,-4] -> sorted [-4,-1,-1,0,1,2].
# i = 1 (-1): l = 2 (-1), r = 5 (2) -> sum 0 -> add [-1,-1,2]. Then l = 3 (0), r = 4 (1) -> add [-1,0,1].
# i = 2 is also -1, equals nums[1] -> skipped. Result [[-1,-1,2],[-1,0,1]].

#- Time: O(n^2)  sort is O(n log n), then each i runs one O(n) two-pointer pass.
#- Space: O(1)  extra variables only, the output list isn't counted.

# =============================================================================
#11 Container With Most Water
# =============================================================================

#1. Restate the problem
#"So we're given an array of heights, each one is a vertical line. We need to pick two lines that, together with
# the x-axis, hold the most water, and return that max amount."

#2. Clarifying questions
#Do I only need the max area, or also which two lines produce it?
#If several pairs tie for the max area, does it matter which one I find? (Only matters if the pair is needed.)
#Should I treat the input as read-only? (The two pointers approach never changes it anyway.)

#3. Strategy/method, trade offs
#Two pointers from both ends. Area = min(height[l], height[r]) * (r - l). Then move the pointer at the SHORTER line inward:
#the width is shrinking, so the only way to beat the current area is to find a taller shorter-side.
#Why it fits: The shorter line limits the water height. Moving the taller line cannot improve that limit, so I move the shorter side and look for a taller one.
#- Alternatives I considered: Brute force checking every pair, which is simpler but takes O(n^2) time.
#- I'm going with: Two pointers because I can safely skip pairs that cannot produce a larger area, giving O(n) time and O(1) extra space.
#- Trade off: The key reasoning is less obvious than brute force: I need to explain why moving the taller line cannot help.
#4. Edge cases
#Two lines only [1,1] -> one container, area 1.
#All heights equal -> the widest pair wins, so the first area computed is already the max.
#A height of 0 on one side -> area 0, move that pointer and keep going.
#Strictly increasing or decreasing heights -> pointers still converge in n - 1 steps.

#1st solution- Two Pointers Method
class Solution:
    def maxArea(self, height: List[int]) -> int:
        # Time: O(n), Space: O(1)
        l, r = 0, len(height) - 1 #start with the widest possible container
        best = 0 #max area seen so far

        while l < r: #stops when the pointers meet, since a container needs two different lines
            area = min(height[l], height[r]) * (r - l) #shorter line sets the height, index gap is the width
            best = max(best, area) #keep the bigger one

            if height[l] < height[r]: #left line is shorter
                l += 1 #move the shorter side, it's the one limiting the area
            else: #right is shorter or equal
                r -= 1

        return best

# 1st Solution Logic:
# Start at max width. Every step the width shrinks by 1, so the area can only improve if the limiting height goes up.
# The limiting line is the shorter one, so that's the pointer we throw away.
# Moving the taller pointer would leave the same (or smaller) cap with less width, so it can never be better.
# Tracing [1,8,6,2,5,4,8,3,7]: l = 0, r = 8 -> min(1,7) * 8 = 8, move l. l = 1, r = 8 -> min(8,7) * 7 = 49 -> best.
# Nothing after that beats 49.

#- Time: O(n)  each step moves one pointer inward, so at most n - 1 steps.
#- Space: O(1)  only l, r, area and best.


#2nd solution- Brute Force (check every pair), the fallback baseline
class Solution:
    def maxArea(self, height: List[int]) -> int:
        # Time: O(n^2), Space: O(1)
        best = 0
        for i in range(len(height)): #left line
            for j in range(i + 1, len(height)): #right line, always after i
                area = min(height[i], height[j]) * (j - i) #shorter line sets the height, index gap is the width
                best = max(best, area)
        return best

# 2nd Solution Logic:
# Try every pair of lines and keep the biggest area. Obviously correct, but too slow for n up to 10^5.
# The two pointer solution gets the same answer because it safely skips pairs that can't beat the current best.

#- Time: O(n^2)  every pair of lines is checked.
#- Space: O(1)  only best and area.


# =============================================================================
#75 Sort Colors
# =============================================================================

#1. Restate the problem
#"So we're given an array with only 0s, 1s and 2s, representing red, white and blue, and I need to sort it in place
# so all 0s come first, then 1s, then 2s, without using a library sort function."

#2. Clarifying questions
#Is a one-pass solution required, or is a two-pass counting solution acceptable?
#Does O(1) extra space have to be strict, or is a small fixed-size count array fine?
#Should I defensively handle values outside 0, 1, 2, or can I trust the input?

#3. Strategy/method, trade offs
#Pattern: Three pointers (Dutch National Flag), one pass. l = where the next 0 goes, r = where the next 2 goes, i = scanner.
#Why it fits: There are only three values, so I can grow the 0 section from the left and the 2 section from the right while scanning the unknown middle.
#If nums[i] is 0, swap with l and move both l and i. If it's 2, swap with r and move only r.
#If it's 1, just move i. O(n) time, O(1) space.
#- Alternatives I considered: Counting sort (count the 0s, 1s, 2s, then overwrite) is also O(n) time and O(1) space, and is easier to get right, but it takes two passes.
#- I'm going with: Dutch National Flag because it sorts in one pass without extra space.
#- Trade off: The pointer rules are easier to mess up, especially not moving i after swapping with r because the value swapped in has not been checked yet.
#4. Edge cases
#Single element -> nothing to do.
#Already sorted [0,1,2] -> every swap is with itself or skipped, fine.
#All the same value [2,2,2] -> every element swaps with r until i passes r.
#Reverse order [2,1,0] -> 2 goes to the back, then the 0 gets pulled to the front.

#1st solution- Three Pointers (Dutch National Flag)
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        # Time: O(n), Space: O(1)
        l = 0 #boundary: everything LEFT of l is a 0
        r = len(nums) - 1 #boundary: everything RIGHT of r is a 2
        i = 0 #scanner: looks at each unknown element

        while i <= r: #i <= r (not <) because nums[r] hasn't been checked yet
            if nums[i] == 0: #belongs in the front
                nums[i], nums[l] = nums[l], nums[i] #swap it into the 0 section
                l += 1 #the 0 section grew by one
                i += 1 #safe to move on, what we swapped in from l was already examined
            elif nums[i] == 2: #belongs in the back
                nums[i], nums[r] = nums[r], nums[i] #swap it into the 2 section
                r -= 1 #the 2 section grew by one, i stays because the new nums[i] is unchecked
            else: #it's a 1
                i += 1 #1s stay in the middle, move on
        #no return statement needed, we modify nums in place

# 1st Solution Logic:
# The array is split into four zones: [0s | 1s | unknown | 2s], split by l, i and r.
# Everything before l is 0. Between l and i is 1. Between i and r is unknown. After r is 2.
# We only advance i after a 0 or a 1, because the element swapped in from l is always a 1 (already seen).
# After a 2, the element swapped in from r is unknown, so i must stay and check it.
# Tracing [2,0,1]: i = 0 is 2 -> swap with r -> [1,0,2], r = 1. i = 0 is 1 -> i = 1.
# i = 1 is 0 -> swap with l (index 0) -> [0,1,2], l = 1, i = 2. i > r -> done.

#- Time: O(n)  each step either moves i forward or shrinks r, so at most about n steps total.
#- Space: O(1)  three index variables, sorted in place.

# =============================================================================
#26 Remove Duplicates from Sorted Array
# =============================================================================

#1. Restate the problem
#"So we're given a sorted array, and I need to remove the duplicates in place so each value shows up once,
# keep the order, and return k, the number of unique values. The first k spots must hold those values."

#2. Clarifying questions
#Is O(1) extra space strictly required, or would a set / new list be acceptable if it's simpler?
#Should I guard against an empty array even though it may not be in the input, or can I trust the constraints?
#Can I rely on the input being sorted, or should I be defensive if it isn't?

#3. Strategy/method, trade offs
#Pattern: Same direction two pointers (slow and fast) on a sorted array.
#Why it fits: Since equal values are next to each other, fast only needs to compare each value with the last unique value kept at slow - 1.
#- Alternatives I considered: Use a set to remove duplicates, then sort the result to restore order. It is shorter but costs O(n) extra space and ignores that the input is already sorted.
#- I'm going with: Slow and fast pointers because I can overwrite duplicates in place and return slow as the new length.
#- Trade off: The input array is modified, and only the first k values matter after the function returns.
#4. Edge cases
#Empty array -> return 0.
#Single element -> it's unique, return 1.
#All the same [2,2,2] -> only the first is kept, return 1.
#No duplicates [1,2,3] -> every element gets copied onto itself, return len(nums).

#1st solution- Two Pointers Method
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Time: O(n), Space: O(1)
        if not nums: #empty array has no uniques
            return 0

        slow = 1 #slow pointer: next slot for a new unique value (index 0 is always unique, so start at 1)
        for fast in range(1, len(nums)): #fast pointer: scans every element after the first
            if nums[fast] != nums[slow - 1]: #differs from the last unique value we kept -> it's new
                nums[slow] = nums[fast] #copy it into the slow spot (if slow == fast it copies onto itself, harmless)
                slow += 1 #next unique goes one spot to the right
        return slow #like Remove Element we DO return: slow = k, the number of unique values

# 1st Solution Logic:
# Everything LEFT of slow is the unique values, packed at the front in sorted order.
# nums[slow - 1] is always the last unique value we kept, so comparing against it is how we detect a new value.
# Duplicates are just skipped; they get overwritten later or end up past index k, where we don't care.
# Tracing [0,0,1,1,2]: slow = 1. fast = 1 (0) equals nums[0] -> skip. fast = 2 (1) differs -> nums[1] = 1, slow = 2.
# fast = 3 (1) equals nums[1] -> skip. fast = 4 (2) differs -> nums[2] = 2, slow = 3 -> return 3, nums = [0,1,2,...].

#- Time: O(n)  fast visits each element once.
#- Space: O(1)  only two index variables, nums is modified in place.


#2nd solution- Set + Sort (in case they don't want to rely on the sorted order), simpler but uses extra space
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Time: O(n log n), Space: O(n)
        nums[:] = sorted(set(nums)) #set drops duplicates, sorted restores the order, nums[:] overwrites the ORIGINAL list in place
        return len(nums) #k = number of unique values

# 2nd Solution Logic:
# A set removes duplicates for us, then sorting puts the values back in order.
# nums[:] = ... matters: plain nums = ... would only rebind the local name and the original list wouldn't change.
# This is short and correct, but it ignores that the input is already sorted and breaks the O(1) space requirement,
# so the two pointer solution is the one to lead with.

#- Time: O(n log n)  building the set is O(n), sorting the unique values is O(n log n).
#- Space: O(n)  the set and the sorted list hold up to n values.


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
#Why it fits: Read scans each run of repeated characters, while write places the compressed character and count at the front. The compressed result cannot be longer than the original.
#- Alternatives I considered: Building a new list with itertools.groupby and copying it back over chars, which is simpler to reason about but uses O(n) extra space.
#- I'm going with: Read / write pointers because I can scan and overwrite the array in place in O(n) time and O(1) extra space.
#- Trade off: There is more bookkeeping because counts of 10 or more must be written one digit at a time, and I need to keep read ahead of write.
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




# ####################################################################################################
# FILE: everything_else_formatted__1_.py
# ####################################################################################################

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
        def get_start(interval):
            return interval[0]  #the start of an interval
        intervals = sorted(intervals, key=get_start)  #sort a copy by start, so overlapping intervals end up next to each other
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
        def get_start(interval):
            return interval[0]  #the start of an interval
        intervals = sorted(intervals, key=get_start)  #sort by start so any conflict is between neighbors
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
        def get_start(interval):
            return interval[0]  #the start of an interval
        for start, end in sorted(intervals, key=get_start):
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
        def freq_then_word(pair):
            return (-pair[1], pair[0])  #pair = (word, freq), so negative freq first, then the word alphabetically
        return [w for w, _ in heapq.nsmallest(k, count.items(), key=freq_then_word)]  #smallest by (-freq, word) = most frequent, then alphabetical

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
