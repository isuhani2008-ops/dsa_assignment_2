# ==========================================================
# 4️⃣ STACK USING SLL
# ==========================================================

class StackNode:

    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:

    def __init__(self):
        self.top = None

    # Push operation
    def push(self, data):

        new_node = StackNode(data)

        new_node.next = self.top
        self.top = new_node

    # Pop operation
    def pop(self):

        if self.top is None:
            return "Stack Underflow"

        popped = self.top.data
        self.top = self.top.next

        return popped

    # Display stack
    def display(self):

        temp = self.top

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Example
print("\nSTACK USING SLL")

stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

stack.display()

print("Popped:", stack.pop())

stack.display()


# ----------------------------------------------------------
# Complexity
#
# push() = O(1)
# pop() = O(1)
#
# Space Complexity = O(n)
# ----------------------------------------------------------


