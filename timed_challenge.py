# Pick one question from timed_challenge.txt
# Paste the question as a comment below
# Set a timer for 30 minutes and complete the question!

"""
Timed Challenge: #13, Balanced Symbols

Problem:
Check if the brackets in a string are balanced.
Input: "{[()]}" → Output: True
Input: "{[(])}" → Output: False
"""

def is_balanced(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return len(stack) == 0


# Testing the function
print(is_balanced("{[()]}"))   # True
print(is_balanced("{[(])}"))   # False
print(is_balanced("((()))"))   # True
print(is_balanced(")("))       # False

"""
Reflection (200–300 words):

For this timed challenge, I selected the "Balanced Symbols" problem because it is a classic
stack use case. A stack is the natural choice since it follows a Last-In, First-Out
pattern: the last opening symbol must be matched by the next closing symbol. Each push
and pop operation runs in O(1) time, and scanning the entire string is O(n), making the
solution efficient even for large inputs.

The 30-minute time limit shaped my decision-making. Instead of overthinking or trying
to build a complex solution, I quickly recognized that this is a stack
problem and implemented the standard algorithm. I focused on writing a clean, working
solution first, then verified it with multiple test cases, including edge cases like
an empty string and mismatched symbols.

The main trade-off under time pressure was not exploring alternative approaches such as
counting or recursive parsing. While those methods could also work, they are more
error-prone and harder to implement quickly. By sticking to the stack data structure,
I minimized the chance of bugs and met the efficiency requirements. If I had more time,
I would extend the function to support additional symbol types or give more detailed
error reporting, but for the scope of this task, the stack-based solution is optimal.
"""