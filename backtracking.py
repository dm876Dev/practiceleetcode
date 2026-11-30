#DFS with bility to reverse a choice
#sudoko solver, word search, subset ans permutation, containt based problems like n queens, combinations



#recursive dfs
#base case is leaf means reached solution, store copy of path if we didnt wed overwigte all our answers
#each step try all valid next choices or edges from current case #slicing next string, etc
#prune early, if option breaks contraint skip it, faster the backtracking finsihes 
#[ath.add(edge)
#update stuff updating 
#dfs recursive call
#revert() undo decision made


#Backtracking template

def backtracking(self, n: int) -> List[str]:
  ans = [] #empty list
  
  def dfs(start_index, path, [...additional states]):
#base case is leaf means reached solution, store copy of path otherwise we'd overwrite all our answers
      if is_leaf(start_index):
          ans.append(path[:])  # Add a copy of the path to the result.
          return
   #each step try all valid next choices or edges from current case
      for edge in get_edges(start_index, [...additional states]):
        
          # Prune if needed
          if not is_valid(edge):
              continue
  
          path.add(edge)
          #update stuff
          if additional_states:
              update([...additional states])
  
          dfs(start_index + len(edge), path, [...additional states])
  
          # Revert additional states if necessary, e.g. permutations
          path.pop()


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
        # Time: O(C_n * n), Space: O(n) recursion depth and path, not counting the output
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

# Q: Could I use a stack?
# A: A stack can be used. I chose path not a stack : Path not a stack because we're  building a current solution/combination, 
#vs a stack trackes the nodes waiting to be explored(in a graph or tree)



#BACKTRACKING - Solutions
#Big idea: build every answer ONE CHOICE AT A TIME. Make a choice, explore it recursively (dfs), then UNDO the choice so we can try the next one.
#Only make choices that can still lead to a valid answer (prune), so we don't waste time on dead branches.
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
#
# Q: Why save path[:] and not path?
# A: path is one list that keeps changing. Appending it directly would make every saved subset the same (empty) list.
#
# Q: Why start the recursion at i + 1?
# A: Each element is chosen at most once and only in input order, so [1,2] is built but [2,1] never is.
#
# Q: Why do you save at every call and not only at a base case?
# A: Every partial selection is itself a valid subset, so every node is an answer, not just the leaves.
#
# Q: Why a path list and not a stack?
# A: path is the solution I'm building and undoing. A stack is for nodes waiting to be explored (iterative DFS).
#
# Q: What if the input has duplicates (Subsets II)?
# A: Sort, and skip nums[i] if i > start_index and it equals nums[i - 1]. Code:
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * 2^n), Space: O(n) recursion depth
        nums = sorted(nums)  #duplicates must sit next to each other so we can spot them
        res = []

        def backtrack(start_index, path):
            res.append(path[:])
            for i in range(start_index, len(nums)):
                if i > start_index and nums[i] == nums[i - 1]:  #same value as the previous choice at this level, it would rebuild the same subsets, skip it
                    continue
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return res
#
# Q: How would you do it without recursion?
# A: Bitmask: each number 0..2^n - 1 is a subset. Include nums[j] if bit j is set. Code:
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        return [[nums[j] for j in range(n) if mask >> j & 1] for mask in range(1 << n)]  #1 << n is 2^n, mask >> j & 1 reads bit j of the mask
#
# Q: What if n is huge and I can't hold all 2^n subsets?
# A: Make it a generator (yield instead of append). Memory stays O(n).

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
#
# Q: How is this different from the 1st solution?
# A: Same 2^n subsets. This one saves only at the leaves using a yes/no decision per element. The loop version saves at every node.
#
# Q: Which one is better?
# A: Same complexity. The loop version adapts to Combination Sum and Subsets II. This one is easier to explain.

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
#
# Q: Why would you use this one?
# A: No recursion and very short, but it can't prune, so it doesn't generalize to constrained problems.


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
#
# Q: Why recurse with i and not i + 1?
# A: Reuse is allowed, so I must be able to pick the same number again. i + 1 would be Combination Sum II.
#
# Q: How do you avoid duplicate combinations like [2,3] and [3,2]?
# A: The loop only looks at candidates from start_index on, so every combination is built in one fixed order.
#
# Q: Why do you need the remaining < 0 check?
# A: It stops branches that overshot. Without it the recursion would keep adding forever, since it never hits exactly 0.
#
# Q: What if candidates could be zero or negative?
# A: It could loop forever. I'd need an extra limit, like a max combination length, because the overshoot prune stops working.
#
# Q: What if you only need the NUMBER of combinations?
# A: Don't backtrack, use DP (Coin Change II): O(target * n). Swapping the two loops counts ordered sequences (Combination Sum IV). Code:
class Solution:
    def countCombinations(self, candidates: List[int], target: int) -> int:
        # Time: O(target * n), Space: O(target)
        dp = [0] * (target + 1)  #dp[a] = number of combinations that add up to a
        dp[0] = 1  #exactly one way to make 0: pick nothing
        for c in candidates:  #candidate on the OUTER loop so each combination is counted once, regardless of order
            for amount in range(c, target + 1):
                dp[amount] += dp[amount - c]  #every way to make (amount - c) plus one more c
        return dp[target]
# (If the ORDER matters, [2,3] and [3,2] count separately, that's Combination Sum IV, and you just swap the two loops.)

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
#
# Q: Why break and not continue?
# A: It's sorted, so once one candidate is too big all later ones are too. continue would pointlessly check them.
#
# Q: Is sorting worth it?
# A: Yes. O(N log N) once, and it prunes a lot of calls.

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
#
# Q: Why would you use this version?
# A: It matches the include/skip way of thinking and is easy to explain. The loop versions prune just as well.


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
#
# Q: Why i > start_index and not i > 0?
# A: i > 0 would also skip a value when the previous equal element is already in my path from a higher level, killing combinations like [1,1,6]. i > start_index only skips duplicates among choices at the same position.
#
# Q: Why do you need to sort?
# A: Duplicate detection compares neighbors, so equal values must be adjacent. It also enables the break.
#
# Q: Why not just use a set to remove duplicate combinations at the end?
# A: It works, but it builds every duplicate branch first. Skipping them while building is much faster.
#
# Q: What's the difference between this and Combination Sum?
# A: Combination Sum reuses elements (recurse with i) and has no duplicates. This one uses each element once (i + 1) and needs the skip rule.
#
# Q: What if I wanted every subset of the array that sums to the target, including how many ways, but the duplicates counted separately?
# A: No skip rule needed. If duplicates count as different elements, every index is distinct.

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
#
# Q: Why is this a good alternative?
# A: There's no tricky skip rule. Dedupe comes from looping over distinct values, and the only care is restoring the counter.
#
# Q: Why do you need to put the count back after the recursion?
# A: The counter is shared state. If I don't restore it, sibling branches see fewer copies and miss combinations.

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
#
# Q: Why isn't this the preferred answer?
# A: It explores every duplicate branch before throwing the result away, which blows up with many repeats.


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
#
# Q: Why return [] for empty input and not [""]?
# A: With no digits there are no combinations. Without the early return, the base case would save one empty string.
#
# Q: Why don't you need path[:] here like in Subsets?
# A: I save "".join(path), which is a new string, so later changes to path can't affect it.
#
# Q: What's the time complexity, exactly?
# A: Up to 4^n combinations (digits 7 and 9 have 4 letters), each joined in O(n): O(4^n * n).
#
# Q: What if the output is too big to hold in memory?
# A: Make it a generator: yield "".join(path) instead of appending. Memory stays O(n).
#
# Q: How would you turn this into a real phone word search (T9)?
# A: Keep a trie of dictionary words and only continue while the path is a prefix in the trie.
#
# Q: How do you handle a different keypad or invalid digits?
# A: Take the mapping as a parameter and use phone.get(digit, "") (or validate and raise) for unknown digits.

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
#
# Q: When would you use this over backtracking?
# A: It's short and has no recursion, but it holds the whole growing list and can't prune.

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
#
# Q: Would you write this in an interview?
# A: I'd mention it after the backtracking version. It shows the problem is a Cartesian product.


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
#
# Q: Why do you need the used array, but Subsets didn't?
# A: Subsets only moves forward from start_index, so repeats are impossible. Here any unplaced number can go anywhere, so I track which are used.
#
# Q: Why reset used[i] after the recursion?
# A: The array is shared across the search. After a branch, the number must be available again for other positions.
#
# Q: What if the array has duplicates (Permutations II)?
# A: Sort, and skip nums[i] if it equals nums[i - 1] and used[i - 1] is False. Code:
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        # Time: O(n * n!), Space: O(n)
        nums = sorted(nums)  #equal values must be adjacent
        res = []
        used = [False] * len(nums)

        def backtrack(path):
            if len(path) == len(nums):
                res.append(path[:])
                return
            for i in range(len(nums)):
                if used[i]:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:  #same value as the previous one and the previous copy isn't in the path, so choosing this copy first would repeat an arrangement
                    continue
                used[i] = True
                path.append(nums[i])
                backtrack(path)
                path.pop()
                used[i] = False

        backtrack([])
        return res
#
# Q: What if I only want permutations of length k?
# A: Change the base case to len(path) == k. The count becomes n! / (n - k)!.
#
# Q: How is this different from Combination Sum?
# A: In combinations order doesn't matter, so I move forward with start_index. In permutations every unused element is a candidate at every position.
#
# Q: How would you get the next permutation in order instead of all of them?
# A: It's a different O(n) algorithm: find the rightmost i with nums[i] < nums[i + 1], swap it with the smallest bigger value to its right, reverse the suffix.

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
#
# Q: What's the downside of swapping?
# A: It temporarily modifies the input (restored at the end), isn't thread safe, and doesn't give lexicographic order.
#
# Q: Why is the swap back needed?
# A: Each branch needs the array in exactly the state before the choice, so the next swap starts from the right place.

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
#
# Q: Why use backtracking over this?
# A: Backtracking can prune a branch when a constraint fails (N-Queens, Sudoku). This builds every full permutation first.





