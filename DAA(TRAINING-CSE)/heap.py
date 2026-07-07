# Max Heap (Very Easy)

heap = []

# Insert into Heap
def insert(x):
    heap.append(x)

    i = len(heap) - 1

    # Move upward
    while i > 0:
        p = (i - 1) // 2   # Parent index

        if heap[i] > heap[p]:
            heap[i], heap[p] = heap[p], heap[i]
            i = p
        else:
            break


# Delete Maximum Element
def delete():
    if len(heap) == 0:
        return

    print("Deleted:", heap[0])

    # Put last element at root
    heap[0] = heap[-1]
    heap.pop()

    i = 0

    # Move downward
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i

        if left < len(heap) and heap[left] > heap[largest]:
            largest = left

        if right < len(heap) and heap[right] > heap[largest]:
            largest = right

        if largest == i:
            break

        heap[i], heap[largest] = heap[largest], heap[i]
        i = largest


# Show Maximum
def maximum():
    print("Maximum =", heap[0])


# Display Heap
def display():
    print(heap)


# ---------------- Main Program ----------------

insert(45)
insert(20)
insert(14)
insert(12)
insert(31)

display()

maximum()

delete()

display()