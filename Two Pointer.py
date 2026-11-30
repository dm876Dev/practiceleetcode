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

