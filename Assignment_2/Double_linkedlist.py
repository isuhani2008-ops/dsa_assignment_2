# ==========================================================
# 3️⃣ DOUBLY LINKED LIST (DLL)
# ==========================================================

class DLLNode:

    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:

    def __init__(self):
        self.head = None

    # Insert at end
    def insert(self, data):

        new_node = DLLNode(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    # Display forward
    def display_forward(self):

        temp = self.head

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")


# Example
print("\nDOUBLY LINKED LIST")

dll = DoublyLinkedList()

dll.insert(1)
dll.insert(2)
dll.insert(3)

dll.display_forward()


# ----------------------------------------------------------
# Complexity
#
# Insertion = O(n)
# Traversal = O(n)
#
# Space Complexity = O(n)
# ----------------------------------------------------------
