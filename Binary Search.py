#BINARY SEARCH - Solutions
#Time complexity template: every loop iteration throws away HALF of the remaining search space, so it's O(log n). TIME COMPLEXITY LOGARITHMIC.
#Everything below is built from my two templates, so I'm pasting them here as the reference.
#
#TEMPLATE 1: Classic binary search (find an exact target)
#   def binary_search(arr: list, target: int):
#       left, right = 0, len(arr) - 1  # initialize left and right pointers at the ends of the array
#       while left <= right:  # while they haven't crossed (= includes the case where they point at the same element)
#           mid = (left + right) // 2  # find the middle index
#           if arr[mid] == target:  # check if the middle element is the target
#               return mid  # we found our target!
#           elif arr[mid] < target:  # middle element is smaller than target
#               left = mid + 1  # search the right half -> shift left to 1 past mid
#           else:  # middle element is larger than target
#               right = mid - 1  # search the left half -> shift right to 1 prior to mid
#       return -1  # target is not in the array!
#
#TEMPLATE 2: Binary search on a monotonic condition (First True binary search)
#   The condition only changes in ONE direction, like [False, False, False, True, True, True].
#   We're looking for the FIRST True, not just any True, so when we find one we keep searching earlier.
#   def binary_search(arr, target):
#       left, right = 0, len(arr) - 1
#       first_true_index = -1  # best candidate so far; -1 means no True was found
#       while left <= right:
#           mid = (left + right) // 2
#           if feasible(mid):  # does mid satisfy the condition (True or False)
#               first_true_index = mid  # store it as the best candidate so far
#               right = mid - 1  # keep exploring earlier indexes to find the FIRST True
#           else:
#               left = mid + 1  # not feasible, search the right half
#       return first_true_index  # first True index, or -1 if no valid candidate was found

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
#Can the array ever be empty? (I read nums[-1] right away, so an empty input would crash; if it's possible I'd guard it and return None or raise.)
#Was the array sorted ascending before it was rotated? (My check "nums[i] <= nums[-1]" assumes ascending; a descending array would flip every comparison.)
#Do I need the minimum value only, or also how many times it was rotated? (The index of the minimum is the rotation count, and the same search already finds it.)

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
#Can the array be empty, and how long can it get? (An empty input has no peak to return, and a huge length is what makes an O(n) scan too slow.)
#If equal neighbors were ever allowed, would a plateau count as a peak? (My "go uphill" argument relies on neighbors being different; with plateaus I can't always discard half and the worst case drops to O(n).)
#Will I be asked this many times on the same array? (If so, the index of the global maximum is always a peak, so one O(n) pass up front would make every later query O(1).)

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
#What range can n be in? (If it can go past 32 bits, I'd use a long in Java or C++ for k * (k + 1) / 2 so the multiplication doesn't overflow. Python is fine.)
#Can n be 0? (Then no row is complete and the answer is 0, so I'd make sure my search bounds handle it.)
#Is a closed-form formula acceptable, or do they want to see a search? (The formula is O(1) but leans on floating point or an exact integer root, so I'd show the search first and mention the formula as an optimization.)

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
#How large can x be? (If it can exceed 32 bits I still use x + 1 as the upper bound, and in Java or C++ I'd compare mid > x / mid so mid * mid never overflows.)
#Can I stay in exact integer math, or are floating point operations fine? (Floats can be off by one right next to perfect squares, so I'd rather stay in integers.)
#If a follow-up wants decimal digits, how many? (Rounding down is a pure integer search, but decimals turn it into a search on floats that stops at a tolerance like 1e-6.)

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
