"""
Lesson 01.1 - Comments in Python
================================
What you will learn:
1. What a comment is and why we write comments
2. Single-line comments (#)
3. Inline comments (commenting at the end of a line of code)
4. Multi-line comments (stacking # lines)
5. Triple-quoted strings vs. real comments (and what a docstring is!)
6. Commenting out code to temporarily disable it
7. How to write good comments (and avoid useless ones)

How to run after you finish writing the code:
    python python/beginner/01_comments_and_print/01_comments.py
"""

# ---------------------------------------------------------------------------
# 1. WHAT IS A COMMENT?
# ---------------------------------------------------------------------------
# A comment is a note in your code meant for HUMANS (you later, teammates,
# or anyone visiting your GitHub repo).
#
# When Python runs your file, it completely IGNORES comments.
# In Python, a single-line comment starts with the '#' symbol.
# Everything after '#' on that same line is ignored by Python.

# TODO 1:
# Below this line, write a print() statement that displays a short greeting
# (for example: "Hello, I am learning Python!").
# Notice how Python runs your print() line and ignores all the '#' comments.

# How to write print() statements:
#   - print("Hello, I am learning Python!")  # prints a greeting

# How to run your code:
#   1. Save this file (Ctrl + S or Cmd + S)
#   2. Open a terminal (Ctrl + ` or Cmd + `)
#   3. Run the command to run this file:
#      python python/beginner/01_comments_and_print/01_comments.py

# In the below space, write your print() statement below this line (and above the next comment block):





# ---------------------------------------------------------------------------
# 2. INLINE COMMENTS
# ---------------------------------------------------------------------------
# You can also write a comment on the SAME line right after your code.
# PEP 8 (Python's official style guide) recommends:
#   - At least TWO spaces between the code and '#'
#   - ONE space after '#'
# Example shape:
#   variable = value  # Short note explaining what it stores

# TODO 2:
# Create a variable called `age` with a number, and add an inline comment
# two spaces after it explaining what it stores.
# Then print `age` on the next line.





# ---------------------------------------------------------------------------
# 3. MULTI-LINE COMMENTS (THE OFFICIAL PYTHON WAY)
# ---------------------------------------------------------------------------
# Some languages (like C, Java, JavaScript) have /* ... */ for multi-line
# comments. Python does NOT have a special multi-line comment syntax.
#
# In Python, the standard way to write a multi-line comment is simply to put
# '#' at the start of every line:
#
#   Line 1 of my note
#   Line 2 of my note
#   Line 3 of my note
#
# Tip: In VS Code, highlight multiple lines and press Ctrl + / (Cmd + / on Mac)
# to toggle '#' comments on all of them at once!

# TODO 3:
# Write your own 3-line comment using '#' explaining WHY you are learning
# Python. Then write a print() line confirming Python skipped those comments.




# ---------------------------------------------------------------------------
# 4. TRIPLE-QUOTED STRINGS VS. REAL COMMENTS (DOCSTRINGS!)
# ---------------------------------------------------------------------------
# You will often see triple quotes (""" ... """ or ''' ... ''') used for
# multi-line notes. Technically, Python treats these as TEXT (strings), not
# true comments.
#
# IMPORTANT RULES FOR __doc__ (DOCSTRINGS):
#   1. ONLY the VERY FIRST statement in a file (or inside a function/class)
#      is saved as `__doc__` — as long as it is a string literal.
#      (Regular '#' comments above it do NOT block it, because '#' comments
#      are ignored and do not count as statements.)
#   2. `__doc__` stores the ENTIRE first triple-quoted BLOCK (all of its
#      lines), NOT just the first line!
#   3. Any later triple-quoted string — even if there is NO running code
#      between the two blocks, and NO code after it — is NOT added to
#      `__doc__`. Python reads it, sees nothing storing it, and discards it.
#   4. If ANY real code (like `x = 1` or `print(...)`) appears BEFORE the
#      first triple-quoted string, then `__doc__` becomes `None`.
#   5. If you DO want to print a second or third multi-line note later,
#      assign it to a variable first:
#          note = """
#          Line 1
#          Line 2
#          """
#          print(note)
#
#   Note on style: PEP 8 prefers '#' for regular multi-line comments. Also,
#   indentation still matters for triple-quoted strings inside functions/loops
#   (wrong indentation raises an IndentationError).
#
#   Picking specific lines from `__doc__`:
#     `__doc__.strip().splitlines()` splits the docstring into a list of lines:
#       - [0]    -> 1st line only
#       - [1]    -> 2nd line only
#       - [0:3]  -> first 3 lines (called "slicing": stops before index 3!)

# TODO 4a:
# Write a 2-line unassigned triple-quoted note below using """ ... """.
# (When you run the file, notice it does NOT print and does NOT join __doc__!)





# TODO 4b:
# Print `__doc__` so you can see the ENTIRE docstring block from the top of
# this file!
# (Bonus: try printing only the first line with `__doc__.strip().splitlines()[0]`,
#  or the first 3 lines with `__doc__.strip().splitlines()[0:3]`.)





# ---------------------------------------------------------------------------
# 5. COMMENTING OUT CODE (TEMPORARILY DISABLING IT)
# ---------------------------------------------------------------------------
# Developers often put '#' in front of a line of code while testing or
# debugging so it won't run without deleting it.

# TODO 5:
# Write TWO print() statements below:
#   - Leave the first one active (it should print).
#   - Comment out the second one with '#' (it should NOT print).





# ---------------------------------------------------------------------------
# 6. WRITING GOOD COMMENTS
# ---------------------------------------------------------------------------
# A good comment explains WHY something non-obvious is done — not WHAT the
# code already clearly says.
#
# Example situation:
#   Computers/Python usually start counting at 0 (0, 1, 2, 3...),
#   while humans expect page numbers in a book or website to start at 1
#   (Page 1, Page 2, Page 3... — never Page 0).
#
# BAD comment (just repeats the obvious code):
#   page = page + 1  # add 1 to page
#
# GOOD comment (explains WHY to the reader):
#   page = page + 1  # Show page numbers starting at 1 for users, not 0.
#
# Common developer tags inside comments:
#   TODO:  something you still need to build or finish
#   FIXME: something broken or buggy that needs fixing
#   NOTE:  an extra explanation for future readers

# TODO 6:
# Create a variable `page = 0`, add 1 to it (`page = page + 1`), and write a
# GOOD inline comment explaining WHY (not just "add 1 to page"). Then print it.
