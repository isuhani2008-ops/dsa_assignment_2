# ==========================================================
# 6️⃣ PARENTHESES CHECKER
# ==========================================================

def is_balanced(expression):

    stack = []

    for char in expression:

        # Push opening brackets
        if char in "({[":
            stack.append(char)

        # Check closing brackets
        elif char in ")}]":

            if not stack:
                return False

            top = stack.pop()

            if (char == ")" and top != "(") or \
               (char == "}" and top != "{") or \
               (char == "]" and top != "["):
                return False

    return len(stack) == 0


# Example
print("\nPARENTHESES CHECKER")

expr = "{[()]}"

if is_balanced(expr):
    print("Balanced Parentheses")
else:
    print("Not Balanced")


# ----------------------------------------------------------
# Complexity Discussion
#
# Each character is processed once.
#
# Time Complexity = O(n)
#
# Stack operations push/pop take O(1)
#
# Space Complexity = O(n)
# In worst case all brackets are stored in stack.
# ----------------------------------------------------------