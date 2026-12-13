"""Part 4: implement sift-down and complete the Heapsort loop."""


def min_heapify_down(arr, i, heap_size):
  """Repair the heap at i in place and return None.

  Preconditions: 0 <= heap_size <= len(arr). For a nonempty heap,
  0 <= i < heap_size and i's child subtrees are already min-heaps.
  An empty heap with i = 0 is allowed and requires no action.
  Indices heap_size onward are outside the heap and must not change.
  """
  while 2 * i + 1 < heap_size:
    child = 2 * i + 1
    if child + 1 < heap_size and arr[child + 1] < arr[child]:
      child += 1
    if not (arr[child] < arr[i]):
      break
    arr[i], arr[child] = arr[child], arr[i]
    i = child


def build_min_heap(arr):
  """Provided: build a min-heap from the bottom up, in place."""
  for i in range(len(arr) // 2 - 1, -1, -1):
    min_heapify_down(arr, i, len(arr))


def heap_sort(arr):
  """Sort arr in descending order in place and return the same list."""
  build_min_heap(arr)
  for end in range(len(arr) - 1, 0, -1):
    arr[0], arr[end] = arr[end], arr[0]
    min_heapify_down(arr, 0, end)
  return arr


if __name__ == "__main__":
  from lab_checks import check_heapsort
  raise SystemExit(check_heapsort(min_heapify_down, build_min_heap, heap_sort))