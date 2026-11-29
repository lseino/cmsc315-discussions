"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    values = lst.copy()

    # Each pass moves the largest remaining value toward the right boundary.
    for pass_number in range(len(values) - 1):
        swapped = False
        for index in range(len(values) - 1 - pass_number):
            # Swap only when the left value is greater. Equal elements retain
            # their relative order, which makes this implementation stable.
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True

        # A pass without a swap proves that the list is already sorted.
        if not swapped:
            break

    return values


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Lists with zero or one element are already sorted. Returning a copy keeps
    # the function from modifying the caller's original list.
    if len(lst) <= 1:
        return lst.copy()

    middle = len(lst) // 2
    left = merge_sort(lst[:middle])
    right = merge_sort(lst[middle:])
    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    left_index = 0
    right_index = 0

    # Compare the smallest unmerged value from each sorted half.
    while left_index < len(left) and right_index < len(right):
        # Choosing the left value on equality preserves the original relative
        # order of equal items, so merge sort remains stable.
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # Only one half can contain leftovers; appending both slices is concise.
    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    ratings = [88, 42, 95, 42, 73, 60, 91, 55]
    print(f"Original content ratings: {ratings}")
    print(f"Bubble Sort result:       {bubble_sort(ratings)}")
    print(f"Merge Sort result:        {merge_sort(ratings)}")
    print(f"Original remains intact:  {ratings}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    # This popularity list is partially sorted, allowing bubble sort's early
    # exit to help, while merge sort still guarantees O(n log n) time.
    popularity = [10, 20, 30, 25, 40, 50, 45]
    bubble_result = bubble_sort(popularity)
    merge_result = merge_sort(popularity)
    print(f"Original popularity data: {popularity}")
    print(f"Bubble Sort result:        {bubble_result}")
    print(f"Merge Sort result:         {merge_result}")
    print(f"Results match:             {bubble_result == merge_result}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    edge_cases = {
        "Empty list": [],
        "Already sorted": [1, 2, 3, 4],
        "Reverse sorted": [5, 4, 3, 2, 1],
        "Duplicate values": [4, 2, 4, 1, 2],
        "Single element": [7],
    }

    # Both algorithms should return the same sorted result for every case and
    # should leave each original input list unchanged.
    for label, values in edge_cases.items():
        bubble_result = bubble_sort(values)
        merge_result = merge_sort(values)
        print(
            f"{label}: original={values}, bubble={bubble_result}, "
            f"merge={merge_result}, match={bubble_result == merge_result}"
        )


if __name__ == "__main__":
    main()
