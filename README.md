# Linked List

Read the **Linked List guide (PDF)** before you start.
https://drive.google.com/file/d/1jXGQdSvuUYjGXl-PUuHMUzKWEBGQoARL/view?usp=sharing

**Rules for this assignment**

- The linked list is stored in a **2D array** called `LinkedList` with **6** nodes.
  Each node is a list of two items: `[Data, Pointer]`.
- A pointer is the **index of the next node**. A pointer of `-1` means
  "points to nothing" (the end).
- `FirstNode` is the index of the first node in the linked list (`-1` = empty).
- `FirstEmpty` is the index of the first **free** node (`-1` = full).
- Functions **return** their answer — do not print.

**The example linked list**

Exercises 2–5 are tested on this list (the same list as in the guide):

    Index   Data   Pointer
      0      10       1
      1      20       2
      2      30      -1
      3       5       0      ← FirstNode = 3
      4      -1       5      ← FirstEmpty = 4
      5      -1      -1

    Linked list:  3 → 0 → 1 → 2        5, 10, 20, 30
    Free list:    4 → 5

`5` is at index 3, but it is the **first** item. The pointers give the order,
not the index.

---

## Exercise 1

**Problem:**

Set up an **empty** linked list with **6** nodes.

- `LinkedList` → a global 2D array of 6 nodes. Every node starts with data `-1`.
  Each node points to the **next** node, and the last node points to `-1`.
- `FirstNode` → `-1` (the linked list is empty)
- `FirstEmpty` → `0` (all nodes are free, starting at node 0)

The array must look like this:

    [[-1, 1], [-1, 2], [-1, 3], [-1, 4], [-1, 5], [-1, -1]]

Then write two functions:

`IsEmpty()`

- Return `True` if the linked list has no nodes (`FirstNode` is `-1`), otherwise `False`

`IsFull()`

- Return `True` if there are no free nodes (`FirstEmpty` is `-1`), otherwise `False`

**Careful:** build the array with a loop and `.append()`. Do **not** write
`[[-1, -1]] * 6` — that makes 6 copies of the **same** row.

---

## Exercise 2

**Problem:**

`Traverse()`

Return a list of the data in the linked list, **in linked-list order**.
Return `[]` if the list is empty. Do **not** change the linked list.

1. `CurrentPointer = FirstNode`
2. While `CurrentPointer` is not `-1`:
    - add `LinkedList[CurrentPointer][0]` to your answer
    - move on: `CurrentPointer = LinkedList[CurrentPointer][1]`

**Example (the example list):**

    Input:
      print(Traverse())

    Output:
      [5, 10, 20, 30]

*Hint:* if you got `[10, 20, 30, 5]` you read the array from top to bottom.
Follow the **pointers** instead.

---

## Exercise 3

**Problem:**

Write two functions. Both follow the pointers, just like `Traverse()`.

`Search(Data)`

- Return the **index** of the node that holds `Data`
- Return `-1` if `Data` is not in the linked list

`CountNodes()`

- Return how many nodes are in the linked list

**Example (the example list):**

    Input:                 Output:
      Search(10)             0
      Search(5)              3
      Search(99)             -1
      CountNodes()           4

`Search` returns the **index** (where the node is), not the data.

---

## Exercise 4

**Problem:**

`InsertFront(Data)`

Add `Data` as the new **first** node. Return `True`, or `False` if there are
no free nodes.

1. If `FirstEmpty` is `-1`, return `False`
2. `NewNode = FirstEmpty`
3. `FirstEmpty = LinkedList[NewNode][1]` — do this **before** step 4!
4. Store `Data` in the new node, and point it to the old first node:
   `LinkedList[NewNode][1] = FirstNode`
5. `FirstNode = NewNode`

**Example (the example list):**

    Input:
      print(InsertFront(1))
      print(Traverse())
      print(FirstNode, FirstEmpty)

    Output:
      True
      [1, 5, 10, 20, 30]
      4 5

Node 4 is now `[1, 3]` — it holds 1 and points to node 3 (the old first node).

---

## Exercise 5

**Problem:**

`InsertEnd(Data)`

Add `Data` as the new **last** node. Return `True`, or `False` if there are
no free nodes.

1. If `FirstEmpty` is `-1`, return `False`
2. Take the first free node and move `FirstEmpty` on (like Exercise 4)
3. Store `Data` in the new node and set its pointer to `-1` — it will be last
4. If the list was **empty** → `FirstNode = NewNode`
5. Otherwise → follow the pointers to the **last** node (its pointer is `-1`),
   and point it to the new node

**Example (the example list):**

    Input:
      print(InsertEnd(40))
      print(Traverse())

    Output:
      True
      [5, 10, 20, 30, 40]

Node 4 is now `[40, -1]`, and node 2 (holding 30) changed from `[30, -1]` to `[30, 4]`.

