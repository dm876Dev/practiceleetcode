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

# COMBINED LEETCODE STUDY NOTES
# Source files are included in this order:
# 1. Backtracking
# 2. BFS and DFS
# 3. Binary Search



# ==========================================================================================
# NEXT FILE
# ==========================================================================================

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
# COMBINED LEETCODE STUDY NOTES
# Source files are included in this order:
# 1. Backtracking
# 2. BFS and DFS
# 3. Binary Search



# ==========================================================================================
# NEXT FILE
# ==========================================================================================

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
#- Alternatives: Try every possible root, O(sqrt(n)), or use Newton's method to approximate the square root.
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
        return x * x == num  #the loop stops at floor(sqrt(num)), check whether it's exact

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
# A: Starting above the root and always moving down, the first time x * x is no longer greater than num, x is exactly floor(sqrt(num)). Integer division makes sure it never undershoots below that.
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

