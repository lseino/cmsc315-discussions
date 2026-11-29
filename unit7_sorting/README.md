# Unit 7 Discussion: Sorting Algorithms

## Overview

I implemented Bubble Sort and Merge Sort for a streaming-platform scenario. Both functions returned new sorted lists, leaving the original ratings and popularity data unchanged.

## Implementation

I preserved every instructor TODO prompt and completed both algorithms plus the merge helper. Bubble Sort compared neighboring values and swapped an out-of-order pair. An early-exit flag stopped the algorithm after a pass with no swaps. Merge Sort recursively divided a list into halves and combined sorted halves into a new result. During merging, I selected the left value when two values were equal, preserving stability.

The program sorted two datasets and demonstrated empty, already sorted, reverse-sorted, duplicate-value, and single-element cases. Both algorithms produced matching results for every dataset.

## Performance and Scalability

Bubble Sort used O(n²) average and worst-case time because nested comparisons grew rapidly with input size. Its early exit produced O(n) best-case behavior for already sorted data. Merge Sort consistently used O(n log n) time, making it more scalable for large recommendation lists, although it required O(n) additional merging space. Its divide-and-conquer structure also allowed independent halves to be processed in parallel.

## Stability and Real-World Use

Both implementations were stable. Bubble Sort swapped only when the left value was strictly greater. Merge Sort chose from the left half when values were equal. Stability mattered when content with identical ratings needed to preserve its previous ordering. Merge Sort was appropriate for large trending-content lists, while Bubble Sort could remain understandable and adequate for very small or nearly sorted personal playlists.

## Edge Cases

I tested empty and single-element lists as recursion base cases, an already sorted list for Bubble Sort's early exit, a reverse-sorted list for worst-case behavior, and duplicate values for correct stable ordering.

## Running the Program

```bash
python3 unit7_sorting/unit7_discussion.py
```

No external packages were required.

## Discussion Board Reflection

I learned how algorithm structure determines scalability even when two algorithms produce identical output. Bubble Sort was easier to implement because it repeatedly compared adjacent values and swapped them when necessary. The early-exit flag required careful placement so the algorithm stopped only after a complete pass without swaps. Merge Sort was more challenging because the recursive calls, base case, and merge indexes all had to cooperate. Bubble Sort can perform well on a tiny or already sorted list, but its O(n²) comparison growth makes it unsuitable for millions of streaming recommendations. Merge Sort requires O(n) auxiliary space, yet its O(n log n) running time and divide-and-conquer structure scale far better and offer parallelization opportunities. I preserved stability in Bubble Sort by avoiding swaps between equal values and in Merge Sort by selecting the left-side value first during a tie. Stable ordering matters when two programs share a rating but must retain an earlier ranking, release-time order, or personalization decision. Testing empty, sorted, reverse-sorted, duplicate, and single-element inputs helped verify boundary behavior and showed when each algorithm's strengths and limitations became visible.

## Original Assignment Requirements

All TODO prompts remained visible. The completed program implemented both algorithms, compared multiple datasets, analyzed complexity and stability, and demonstrated five edge cases.
