
# Code Review – ranking.py

## Comment 1: Empty marks dictionary
class_average() will cause ZeroDivisionError when marks is empty.
The function should handle empty input.

## Comment 2: Mutable default argument
honour_list() uses names=[] as a default argument.
This list is shared between function calls and can cause unexpected results.

## Comment 3: Negative percentages
top_student() starts highest at 0.0.
If all student percentages are negative, it returns an empty name.
The function should handle this case properly.
