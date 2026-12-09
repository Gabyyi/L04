# Bug reports for exercise3.py

Line: 3
Problem: Division by zero when the input list is empty, causing a ZeroDivisionError
Example: average([]) raises ZeroDivisionError because len(numbers) is 0
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: IndexError when the text is empty or contains only whitespace, as split() returns an empty list and accessing [0] causes an index error
Example: first_word("") returns IndexError because text.split() returns [] and [0] is invalid
Fix: return text.split()[0] if text.split() else ""

Line: 13
Problem: Division by zero when total is zero, causing a ZeroDivisionError
Example: percent(10, 0) raises ZeroDivisionError because total is 0
Fix: return part / total * 100 if total != 0 else 0
