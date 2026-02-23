# 💻 DSA Practice - Data Structures & Algorithms

Comprehensive collection of **Data Structures and Algorithms implementations** with solutions to fundamental and advanced problems covering arrays, linked lists, trees, graphs, sorting, and searching with interview preparation.

## 🎯 Overview

This repository contains:
- ✅ Core data structures (Arrays, Linked Lists, Stacks, Queues)
- ✅ Tree algorithms (BST, AVL, Segment Trees)
- ✅ Graph algorithms (BFS, DFS, Dijkstra, Floyd-Warshall)
- ✅ Sorting & Searching algorithms
- ✅ Dynamic Programming patterns
- ✅ Greedy algorithms
- ✅ Interview preparation

## 📚 Data Structures

### Arrays & Strings
```python
# 2D Arrays
# Matrix rotation
# Prefix sum arrays
# Sliding window techniques
# Two pointer approach
```

**Key Problems**:
- Two Sum, Three Sum
- Maximum Subarray (Kadane's Algorithm)
- Merge Sorted Arrays
- Rotate Array
- Container with Most Water
- Longest Substring Without Repeating Characters

### Linked Lists
```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def insert(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def reverse(self):
        """Reverse linked list - O(n) time"""
        prev = None
        current = self.head
        while current:
            next_temp = current.next
            current.next = prev
            prev = current
            current = next_temp
        self.head = prev
```

**Key Problems**:
- Reverse Linked List
- Merge Two Sorted Lists
- Remove Nth Node From End
- Detect Cycle
- Find Middle
- LRU Cache

### Stacks & Queues
```python
# Stack operations: push, pop, peek
# Queue operations: enqueue, dequeue
# Monotonic stack/queue
# Call Stack simulation
# Expression parsing
```

### Trees

#### Binary Search Tree
```python
class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None

def inorder_traversal(root):
    """In-order: Left, Root, Right - O(n)"""
    if not root:
        return []
    return inorder_traversal(root.left) + [root.val] + inorder_traversal(root.right)

def search_bst(root, val):
    """Search in BST - O(log n) average, O(n) worst"""
    if not root:
        return None
    if root.val == val:
        return root
    elif val < root.val:
        return search_bst(root.left, val)
    else:
        return search_bst(root.right, val)

def insert_bst(root, val):
    """Insert in BST - O(log n) average"""
    if not root:
        return TreeNode(val)
    if val < root.val:
        root.left = insert_bst(root.left, val)
    else:
        root.right = insert_bst(root.right, val)
    return root
```

**Key Problems**:
- Tree Traversals (In-order, Pre-order, Post-order, Level-order)
- Lowest Common Ancestor (LCA)
- Path Sum
- Serialize/Deserialize Tree
- Construct Tree from Traversals
- Balanced BST

### Graphs

#### Graph Representation
```python
# Adjacency List
graph = {
    0: [1, 2],
    1: [0, 3],
    2: [0, 3],
    3: [1, 2]
}

# Adjacency Matrix
graph = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]
```

#### BFS (Breadth-First Search)
```python
from collections import deque

def bfs(graph, start):
    """BFS traversal - O(V + E)"""
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result
```

#### DFS (Depth-First Search)
```python
def dfs(graph, node, visited=None):
    """DFS traversal - O(V + E)"""
    if visited is None:
        visited = set()
    
    visited.add(node)
    print(node, end=' ')
    
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
```

#### Dijkstra's Algorithm
```python
import heapq

def dijkstra(graph, start):
    """Shortest path algorithm - O((V+E) log V)"""
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    pq = [(0, start)]
    
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        
        if current_distance > distances[current_node]:
            continue
        
        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(pq, (distance, neighbor))
    
    return distances
```

## 🔄 Sorting Algorithms

| Algorithm | Time Avg | Time Worst | Space | Stable |
|-----------|----------|-----------|-------|--------|
| Bubble Sort | O(n²) | O(n²) | O(1) | ✅ |
| Selection Sort | O(n²) | O(n²) | O(1) | ❌ |
| Insertion Sort | O(n²) | O(n²) | O(1) | ✅ |
| Merge Sort | O(n log n) | O(n log n) | O(n) | ✅ |
| Quick Sort | O(n log n) | O(n²) | O(log n) | ❌ |
| Heap Sort | O(n log n) | O(n log n) | O(1) | ❌ |
| Counting Sort | O(n+k) | O(n+k) | O(k) | ✅ |

### Quick Sort Implementation
```python
def quicksort(arr):
    """Quick Sort - O(n log n) average - O(n²) worst"""
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    
    return quicksort(left) + middle + quicksort(right)

def quicksort_inplace(arr, low, high):
    """In-place quick sort with partition"""
    if low < high:
        pi = partition(arr, low, high)
        quicksort_inplace(arr, low, pi - 1)
        quicksort_inplace(arr, pi + 1, high)
```

## 🔍 Searching Algorithms

### Binary Search
```python
def binary_search(arr, target):
    """Binary Search - O(log n)"""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1

def binary_search_recursive(arr, target, left, right):
    """Recursive Binary Search"""
    if left > right:
        return -1
    
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)
```

## 🎯 Dynamic Programming

### Fibonacci
```python
# Recursive (worst - O(2^n))
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

# Memoization (better - O(n))
def fib_memo(n, memo={}):
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

# Tabulation (best - O(n))
def fib_tab(n):
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]
```

### Longest Common Subsequence (LCS)
```python
def lcs(s1, s2):
    """LCS using DP - O(m*n)"""
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i-1] == s2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]
```

## 💡 Interview Questions & Solutions

**Q1: Two Sum**
```python
def two_sum(nums, target):
    """Find two numbers that sum to target - O(n) time"""
    seen = {}
    for num in nums:
        complement = target - num
        if complement in seen:
            return [seen[complement], nums.index(num)]
        seen[num] = nums.index(num)
    return []
```

**Q2: Merge K Sorted Lists**
```python
def merge_k_lists(lists):
    """Merge K sorted linked lists - O(N log K)"""
    import heapq
    heap = []
    for i, l in enumerate(lists):
        if l:
            heapq.heappush(heap, (l.val, i, l))
    
    dummy = Node(0)
    current = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        current.next = node
        current = current.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    
    return dummy.next
```

## 🎓 Learning Path

```
Beginner
├── Arrays & Strings
├── Sorting & Searching
└── Basic Linked Lists

Intermediate
├── Trees & BST
├── Graphs & BFS/DFS
└── Basic DP

Advanced
├── Advanced DP (LCS, Edit Distance)
├── Advanced Graphs (Dijkstra, Floyd-Warshall)
├── Greedy Algorithms
└── Segment Trees & Fenwick Trees
```

## 🌟 Portfolio Value

✅ Fundamental algorithm expertise
✅ Interview preparation
✅ Time/space complexity understanding
✅ Multiple solution approaches
✅ Edge case handling
✅ Production-ready code

## 📄 License

MIT License - Educational Use

---

**Setup**:
```bash
# Clone repo
git clone https://github.com/Sunny-commit/DSA_Practice.git
cd DSA_Practice

# Run specific solution
python solution_name.py

# Run tests
python -m pytest
```

