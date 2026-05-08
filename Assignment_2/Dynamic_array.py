# ==========================================================
# 1️⃣ DYNAMIC ARRAY
# ==========================================================

class DynamicArray:

    def __init__(self):
        self.capacity = 1
        self.size = 0
        self.arr = [None] * self.capacity

    # Resize array when full
    def resize(self, new_capacity):

        new_arr = [None] * new_capacity

        for i in range(self.size):
            new_arr[i] = self.arr[i]

        self.arr = new_arr
        self.capacity = new_capacity

    # Append element
    def append(self, value):

        if self.size == self.capacity:
            self.resize(self.capacity * 2)

        self.arr[self.size] = value
        self.size += 1

    # Remove last element
    def pop(self):

        if self.size == 0:
            return "Array is empty"

        value = self.arr[self.size - 1]
        self.size -= 1
        return value

    # Display array
    def display(self):

        for i in range(self.size):
            print(self.arr[i], end=" ")

        print()


# Example
print("DYNAMIC ARRAY")

da = DynamicArray()

da.append(10)
da.append(20)
da.append(30)

da.display()

print("Popped:", da.pop())

da.display()


# ----------------------------------------------------------
# Complexity Discussion
#
# append() :
# Worst Case = O(n) during resizing
# Amortized Time = O(1)
#
# pop() :
# O(1)
#
# resize() :
# O(n)
#
# Space Complexity:
# O(n)
# ----------------------------------------------------------