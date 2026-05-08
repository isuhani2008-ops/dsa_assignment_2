# ==========================================================
# 2️⃣ SINGLY LINKED LIST (SLL)
# ==========================================================

class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:

    def __init__(self):
        self.head = None

    # Insert at end
    def insert(self, data):

        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node

    # Delete node
    def delete(self, key):

        temp = self.head

        if temp and temp.data == key:
            self.head = temp.next
            return

        prev = None

        while temp and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            return

        prev.next = temp.next

    # Display list
    def display(self):

        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Example
print("\nSINGLY LINKED LIST")

sll = SinglyLinkedList()

sll.insert(10)
sll.insert(20)
sll.insert(30)

sll.display()

sll.delete(20)

sll.display()


# ----------------------------------------------------------
# Complexity
#
# Insertion at end = O(n)
# Deletion = O(n)
# Traversal = O(n)
#
# Space Complexity = O(n)
# ----------------------------------------------------------
