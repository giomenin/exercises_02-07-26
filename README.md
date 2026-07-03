# Python - Fundamentals

Training repository to build a solid Python foundation (Fundamentals 1 level). This is where solved exercises live, with the goal of documenting progress and serving as a study history.

## Structure

```
python-fundamentals/
├── README.md
├── exercises/
│   ├── 01_grade_average.py
│   ├── 02_word_vowel_counter.py
│   └── 03_password_validator.py
```

## Progress

| # | Exercise | Topics practiced | Status |
|---|-----------|---------------------|--------|
| 01 | Grade Average Calculator | `input()`, `float()`, lists, `for`, conditionals | ✅ Done |
| 02 | Word and Vowel Counter | strings, `.upper()`, `.split()`, `for` loops | ✅ Done |
| 03 | Password Validator | string methods (`.isupper()`, `.islower()`, `.isdigit()`), `any()`, lists | ✅ Done |

## Exercise descriptions

### 01 - Grade Average Calculator
Program that takes a dynamic number of grades, calculates the arithmetic average, and reports whether the student passed (average ≥ 6) or failed.

**Main concepts:** user input, type conversion, lists, loops, conditional statements.

### 02 - Word and Vowel Counter
Program that reads a sentence from the user and counts the number of words and vowels (including accented ones), ignoring uppercase/lowercase differences.

**Main concepts:** string manipulation, text normalization (`.upper()`), the `.split()` method for word separation.

### 03 - Password Validator
Program that validates whether a password meets security criteria (minimum length, uppercase letter, lowercase letter, and number), listing every unmet criterion.

**Main concepts:** string methods for character checks, lists to accumulate errors, `any()` to simplify checks.

## Notes

Each exercise was reviewed not just for a working solution, but also for good Python practices (idiomatic/"pythonic" code) and attention to edge cases.