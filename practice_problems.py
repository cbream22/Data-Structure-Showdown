"""
Problem 1: Duplicate Tracker

You are given a collection of product IDs. Some IDs may appear more than once.
Write a function that returns True if any duplicates are found, and False otherwise.

Example:
Input: [10, 20, 30, 20, 40]
Output: True

Input: [1, 2, 3, 4, 5]
Output: False
"""

def has_duplicates(product_ids):
    seen = set()
    for pid in product_ids:
        if pid in seen:
            return True
        seen.add(pid)
    return False

"""
Justification:
I used a set because it allows O(1) average-time lookups and insertions. 
This makes it efficient for checking duplicates while scanning the list once (O(n) total runtime). 
Using a list would require repeated O(n) searches, which is slower.
"""

"""
Problem 2: Order Manager

You need to maintain a list of tasks in the order they were added, and support removing tasks from the front.
Implement a class that supports add_task(task) and remove_oldest_task().

Example:
task_queue = TaskQueue()
task_queue.add_task("Email follow-up")
task_queue.add_task("Code review")
task_queue.remove_oldest_task() → "Email follow-up"
"""

from collections import deque

class TaskQueue:
    def __init__(self):
        self.queue = deque()

    def add_task(self, task):
        self.queue.append(task)

    def remove_oldest_task(self):
        if self.queue:
            return self.queue.popleft()
        return None

"""
Justification:
I used a deque (double-ended queue) because it provides O(1) time complexity 
for both appending to the back and removing from the front. 
Using a Python list would make removals from the front O(n), which is inefficient.
"""

"""
Problem 3: Unique Value Counter

You receive a stream of integer values. At any point, you should be able to return the number of unique values seen so far.

Example:
tracker = UniqueTracker()
tracker.add(10)
tracker.add(20)
tracker.add(10)
tracker.get_unique_count() → 2
"""

class UniqueTracker:
    def __init__(self):
        self.values = set()

    def add(self, value):
        self.values.add(value)

    def get_unique_count(self):
        return len(self.values)
    
"""
Justification:
I used a set because it automatically enforces uniqueness and supports O(1) average-time insertions. 
Keeping everything in a list would require O(n) lookups to avoid duplicates. 
With a set, we can easily track and count unique values in O(1) for each operation.
"""
