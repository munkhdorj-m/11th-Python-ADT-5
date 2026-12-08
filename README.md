# Circular Queue

Read the Abstract Data Types lecture (Circular Queue section) before you start.
https://drive.google.com/file/d/1jXGQdSvuUYjGXl-PUuHMUzKWEBGQoARL/view?usp=sharing

**Rules for this assignment**

- The queue is a global array called `Queue` with **5** elements.
- `HeadPointer` is the index of the **front** item (the next one to leave).
- `TailPointer` is the index of the **back** item (the last one that joined).
- `NumberItems` is how many items are in the queue.
- Empty queue → `HeadPointer = -1`, `TailPointer = -1`, `NumberItems = 0`.
- Do **not** use `.append()` or `.pop()` inside `Enqueue()` and `Dequeue()`.
  Move the pointers yourself and use `Queue[...]`.
- Functions **return** their answer — do not print.
- Every function that changes the queue needs:
  `global Queue, HeadPointer, TailPointer, NumberItems`

**How a circular queue works**

When a pointer goes past the **last** index (4), it **wraps around** to `0`.
So the free places at the front of the array can be used again.

    After Enqueue 10, 20, 30, 40, 50 and Dequeue() twice:
      Index:   0    1    2    3    4
      Queue:  10   20   30   40   50
                         ↑         ↑
                       Head      Tail        NumberItems = 3

    After Enqueue(60)  →  TailPointer was 4, so it wraps to 0:
      Queue:  60   20   30   40   50
               ↑         ↑
             Tail      Head                  NumberItems = 4

    The queue (front to back) is now:  30  40  50  60

- Head and Tail can be in **any** order, so we cannot use them to check for
  full or empty. Use `NumberItems` instead.
- **Empty** when `NumberItems == 0`. **Full** when `NumberItems == 5`.

---

## Exercise 1

**Problem:**

Set up an **empty** circular queue.

- `Queue` → a global array of 5 elements, all `-1`
- `HeadPointer` → `-1`
- `TailPointer` → `-1`
- `NumberItems` → `0`

Then write two functions:

`IsEmpty()`

- Return `True` if the queue has no items, otherwise `False`

`IsFull()`

- Return `True` if the queue has 5 items, otherwise `False`

**Example:**

    Input:                 Output:
      print(Queue)           [-1, -1, -1, -1, -1]
      print(IsEmpty())       True
      print(IsFull())        False

*Hint:* both functions only need `NumberItems`. `TailPointer == 4` does **not**
mean full in a circular queue!

---

## Exercise 2

**Problem:**

`Enqueue(Data)`

Add `Data` to the **back** of the queue.

1. If the queue is full, return `False`
2. If the queue is empty → set `HeadPointer` and `TailPointer` to `0`
3. Otherwise → add 1 to `TailPointer`. If it becomes `5`, set it back to `0`
4. Store `Data` at `Queue[TailPointer]`
5. Add 1 to `NumberItems` and return `True`

**Example:**

    Input:
      for x in [10, 20, 30, 40, 50]:
          Enqueue(x)
      Dequeue()
      Dequeue()
      print(Enqueue(60))
      print(Queue)
      print(HeadPointer, TailPointer, NumberItems)

    Output:
      True
      [60, 20, 30, 40, 50]
      2 0 4

(This example also uses `Dequeue()` from Exercise 3.)

---

## Exercise 3

**Problem:**

`Dequeue()`

Remove the item at the **front** of the queue and return it.

1. If the queue is empty, return `-1`
2. Save the item at `Queue[HeadPointer]` — **before** you move the pointer!
3. Add 1 to `HeadPointer`. If it becomes `5`, set it back to `0`
4. Take 1 from `NumberItems`
5. If the queue is now empty, set `HeadPointer` and `TailPointer` back to `-1`
6. Return the saved item

**Example:**

    Input:
      Enqueue(10)
      Enqueue(20)
      print(Dequeue())
      print(Dequeue())
      print(Dequeue())
      print(HeadPointer, TailPointer, NumberItems)

    Output:
      10
      20
      -1
      -1 -1 0

---

## Exercise 4

**Problem:**

`Peek()`

- Return the item at the **front** of the queue **without** removing it
- Return `-1` if the queue is empty
- Do **not** change the pointers or `NumberItems`

`ShowQueue()`

- Return a string of the items in the queue, from **front to back**,
  separated by one space
- Return `""` if the queue is empty

Start at `HeadPointer` and take `NumberItems` items. Each time the index
becomes `5`, set it back to `0`.

**Example:**

    Input:
      for x in [10, 20, 30, 40, 50]:
          Enqueue(x)
      Dequeue()
      Dequeue()
      Enqueue(60)
      print(Peek())
      print(ShowQueue())

    Output:
      30
      30 40 50 60

*Hint:* if you got `30 40 50` you went from `HeadPointer` to `TailPointer`. That
does not work when the queue wraps around — count `NumberItems` items instead.

---

## Exercise 5

**Problem:**

`Playlist(Songs, Plays)`

A music player keeps its songs in your circular queue. When a song is played,
it goes to the **back** of the queue, so the playlist repeats.

1. Start with an **empty** queue (`-1`, `-1`, `0`)
2. `Enqueue()` each song in `Songs`. If the queue is full, the extra songs are ignored
3. Do this `Plays` times:
    - `Dequeue()` the next song. If it returns `-1`, there are no songs — stop
    - add the song to the list of played songs
    - `Enqueue()` the song again, so it goes to the back
4. Return the list of played songs

**Example:**

    Input:
      print(Playlist(["A", "B", "C"], 5))
      print(Playlist([], 3))

    Output:
      ['A', 'B', 'C', 'A', 'B']
      []

---
