# Algorithm Complexity Analysis

## Time and Space Complexity

| Function | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| binary_search | O(log n) | O(1) | |
| merge_sort | O(n log n) | O(n) | |
| find_duplicates | O(n) for standard IDs | O(n) | |
| top_k_heaviest | O(n log n) | O(n) | |
| shortest_route | O((V + E) log V) | O(V + E) | |

## Notation

- n = Number of input elements
- V = Number of towns
- E = Number of roads
- d = Number of distinct duplicate IDs

## Additional Notes

| Function | What to explain in your own words |
|---|---|
| Binary Search | Search area becomes half every iteration. Only a few variables are needed. |
| Merge Sort | Logarithmic splitting levels, linear merging work and temporary lists. |
| Find Duplicates | Dictionary frequency counting followed by a fixed 10,000-ID scan. |
| Top K Heaviest | Merge sort determines the overall complexity. |
| Shortest Route | Priority queue operations and checking neighbouring towns. |