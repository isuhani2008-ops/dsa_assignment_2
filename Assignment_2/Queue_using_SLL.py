# ==========================================================
# 5️⃣ QUEUE USING SLL
# ==========================================================

class QueueNode:

    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:

    def __init__(self):
        self.front = None
        self.rear = None

    # Enqueue operation
    def enqueue(self, data):

        new_node = QueueNode(data)

        if self.rear is None:
            self.front = self.rear = new_node
            return

        self.rear.next = new_node
        self.rear = new_node

    # Dequeue operation
    def dequeue(self):

        if self.front is None:
            return "Queue Underflow"

        temp = self.front
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return temp.data

    # Display queue
    def display(self):

        temp = self.front

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Example
print("\nQUEUE USING SLL")

queue = Queue()

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

queue.display()

print("Dequeued:", queue.dequeue())

queue.display()


# ----------------------------------------------------------
# Complexity
#
# enqueue() = O(1)
# dequeue() = O(1)
#
# Space Complexity = O(n)
# ----------------------------------------------------------