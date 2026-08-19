"""Module 03 — Strings"""
import re

s = "Hello, Python World!"

# --------------------------------------------------------------- indexing
print(s[0], s[-1], s[7])

# --------------------------------------------------------------- slicing
print(s[0:5])        # 'Hello'
print(s[:5])          # same as above
print(s[7:])           # 'Python World!'
print(s[::-1])          # reversed string
print(s[::2])            # every 2nd character

# --------------------------------------------------------------- methods
print(s.upper(), s.lower())
print(s.strip("!"))                    # strip trailing '!'
print(s.replace("Python", "Java"))
print(s.split(", "))                    # ['Hello', 'Python World!']
print("-".join(["a", "b", "c"]))         # 'a-b-c'
print(s.find("World"), s.startswith("Hello"), s.endswith("!"))
print("123".isdigit(), "abc".isalpha(), "abc123".isalnum())

# --------------------------------------------------------------- formatting
name, score = "Thiru", 91.567
print("{} scored {:.1f}%".format(name, score))     # .format()
print(f"{name} scored {score:.1f}%")                 # f-string (preferred)
print(f"{score:>10.2f}")                              # width + precision

# --------------------------------------------------------------- escapes
print("Line1\nLine2\tTabbed")
print("She said \"hello\"")
print(r"C:\Users\thiru\new_folder")     # raw string: backslashes literal

# --------------------------------------------------------------- multiline
paragraph = """This is line one.
This is line two.
This is line three."""
print(paragraph)

# --------------------------------------------------------------- unicode
text = "café ☕"
encoded = text.encode("utf-8")
print(encoded, encoded.decode("utf-8"))

# --------------------------------------------------------------- regex basics
log_line = "User thiru logged in at 2026-08-19 09:15:03"
match = re.search(r"\d{4}-\d{2}-\d{2}", log_line)
print(match.group() if match else "no date found")

words = re.findall(r"\w+", "clean,   this-messy   text!!")
print(words)

cleaned = re.sub(r"\s+", " ", "too    many     spaces").strip()
print(cleaned)
