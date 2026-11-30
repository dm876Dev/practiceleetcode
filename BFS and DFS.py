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
