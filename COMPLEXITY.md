
# Algorithm Time and Space Complexity

## 1. Binary Search

- Time Complexity: O(log n)
- Space Complexity: O(1)
- Explanation: Binary search repeatedly divides the sorted list into two halves. It uses constant extra space.

## 2. Merge Sort

- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Explanation: Merge sort divides the list into smaller parts and merges them in sorted order. It requires additional memory for merging.

## 3. Find Duplicates

- Time Complexity: O(n + d log d)
- Space Complexity: O(n + d)
- Explanation: A set is used to identify duplicate elements in one traversal. The d unique duplicate elements are then sorted alphabetically using merge sort.

## 4. Top K Heaviest Parcels

- Time Complexity: O(n log n)
- Space Complexity: O(n)
- Explanation: Merge sort orders parcels by descending weight and ascending parcel ID for ties. The first k parcel IDs are returned.

## 5. Shortest Route (Dijkstra's Algorithm)

- Time Complexity: O((V + E) log V)
- Space Complexity: O(V + E)
- Explanation: Dijkstra's algorithm uses a priority queue to find the shortest route in a weighted graph. V represents vertices and E represents edges.

## Additional: Build Graph

- Time Complexity: O(V + E)
- Space Complexity: O(V + E)
- Explanation: The function creates an adjacency dictionary for the towns and roads.
