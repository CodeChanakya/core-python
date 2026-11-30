# Exercises

Six tasks, easiest first. Try each one before you open a hint. Run `./run.sh --test` after every change to see that you have not broken anything.

## 1. Beginner

Run `main.py`. Section 6 shows a list growing in the child and staying empty in the parent. Explain why, and name two ways to get data back from a child.

<details>
<summary>Hint 1</summary>

Think about what a pickle copies, and what `return` does.

</details>

## 2. Beginner

Write `chunked(items, size)`, a generator that yields lists of at most `size` items. It must work on a generator too.

<details>
<summary>Hint 1</summary>

`itertools.islice` takes the next `size` items from an iterator.

</details>

## 3. Intermediate

Write `parallel_sum_of_squares(numbers, processes, chunk_size)` with a pool: map over chunks, then add the partial sums. Prove it equals `sum(n*n ...)`.

<details>
<summary>Hint 1</summary>

The function that squares and adds a chunk must be at the top level of a module.

</details>

## 4. Intermediate

Time `serial_word_count` and `parallel_word_count` on a corpus of 400 documents of 5,000 words, on your machine, with 1, 2 and 4 processes. Is more always faster? Why not?

<details>
<summary>Hint 1</summary>

Starting processes and sending the text both cost time. `src/benchmark.py` is a start.

</details>

## 5. Intermediate

Write `count_evens_shared(numbers, processes)`: each process counts the evens in its share and adds them to one shared `multiprocessing.Value`. The total must always be exact.

<details>
<summary>Hint 1</summary>

`with shared.get_lock():` around the add.

</details>

## 6. Challenge

Use `multiprocessing.shared_memory` so the children read one big list of numbers without copying it to each of them. What can you store in shared memory, and what can you not?

<details>
<summary>Hint 1</summary>

It holds raw bytes. `array` or `memoryview` can interpret them.

</details>

---

A worked answer to exercises 2, 3, 5 is in [`../solutions/`](../solutions/README.md). Open it after you have tried.
