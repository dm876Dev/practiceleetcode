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
