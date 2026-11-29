# Unit 7 Discussion: Sorting for a Streaming Platform

GitHub repository: https://github.com/lseino/cmsc315-discussions/tree/main/unit7_sorting

I implemented stable Bubble Sort and Merge Sort functions for streaming-content ratings and popularity data. Both returned new sorted lists so the original recommendation data remained unchanged. Bubble Sort compared adjacent values and stopped early when an entire pass required no swaps. Merge Sort recursively divided the data, sorted each half, and merged the halves while choosing the left item first during ties to preserve stability.

Some algorithms scale better because their number of operations grows more slowly as input size increases. Bubble Sort uses O(n²) average and worst-case time, so doubling the dataset can produce roughly four times as much comparison work. Merge Sort uses O(n log n) time, which is much more practical for millions of recommendations. It requires O(n) auxiliary space, but its independent subproblems also provide parallelization opportunities on distributed servers.

I would use Merge Sort for a streaming platform's large trending-content lists. It offers predictable performance and can preserve the earlier order of programs with identical ratings. Bubble Sort could remain acceptable for a very small or nearly sorted personal playlist because its early-exit optimization can finish quickly.

The main challenge was coordinating Merge Sort's recursive base case and merge indexes without losing values. I tested empty, sorted, reverse-sorted, duplicate-value, and single-element inputs. These cases confirmed correct boundaries and demonstrated why algorithm selection depends on data size, existing order, memory limits, stability requirements, and the opportunity to divide work across processors.
