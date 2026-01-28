"""
HW02 Task 1: Finding the Maximum and Minimum Elements (40 points)

Problem: Implement a function that finds the maximum and minimum elements
in an array using the Divide and Conquer approach.

Algorithm: Divide and Conquer
- Time Complexity: O(n)
- Space Complexity: O(log n) - recursion stack
- Comparisons: ~3n/2 - 2 (better than naive 2n-2)

Constraints:
- Must use recursion (no iterative loops to scan array)
- Cannot use built-in min() or max() on the whole array
- Return format: tuple(minimum, maximum)

Why Divide and Conquer?
- Naive approach: 2(n-1) comparisons (check each element twice)
- D&C approach: 3n/2 - 2 comparisons by:
  1. Finding min/max of left half
  2. Finding min/max of right half
  3. Comparing the two results (just 2 comparisons!)

Acceptance Criteria:
- Function accepts array of arbitrary length (min 20 bytes) (20 pts)
- Recursive approach was used (10 pts)
- A tuple of (minimum, maximum) is returned (10 pts)
"""

from typing import List, Tuple, Optional


def find_min_max(arr: List[int]) -> Tuple[int, int]:
    """
    Find minimum and maximum elements using divide and conquer.

    This is a wrapper function that handles edge cases and calls
    the recursive helper function.

    Args:
        arr: List of integers (arbitrary length, minimum 20 bytes)

    Returns:
        Tuple of (minimum, maximum)

    Raises:
        ValueError: If array is empty

    Examples:
        >>> find_min_max([3, 1, 7, 4, 2, 8])
        (1, 8)
        >>> find_min_max([5])
        (5, 5)
        >>> find_min_max([9, 3])
        (3, 9)
    """
    # TODO: Handle edge case - empty array
    # if not arr:
    #     raise ValueError("Array cannot be empty")
    if not arr:
        raise ValueError("Array cannot be empty")


    # TODO: Call recursive helper with full array bounds
    # return _find_min_max_recursive(arr, 0, len(arr) - 1)
    return _find_min_max_recursive(arr, 0, len(arr) - 1)


def _find_min_max_recursive(arr: List[int], low: int, high: int) -> Tuple[int, int]:
    """
    Recursive helper function for divide and conquer min/max search.

    Args:
        arr: The input array
        low: Left boundary index (inclusive)
        high: Right boundary index (inclusive)

    Returns:
        Tuple of (minimum, maximum) for arr[low:high+1]

    Algorithm:
        Base Case 1 (single element): low == high
            - Return (arr[low], arr[low])

        Base Case 2 (two elements): high == low + 1
            - Compare and return (min, max)

        Recursive Case:
            1. Calculate mid = (low + high) // 2
            2. Find (left_min, left_max) = recursive(arr, low, mid)
            3. Find (right_min, right_max) = recursive(arr, mid+1, high)
            4. Combine: overall_min = min(left_min, right_min)
                       overall_max = max(left_max, right_max)
            5. Return (overall_min, overall_max)

    Visual trace for [3, 1, 7, 4, 2, 8]:

                        [3, 1, 7, 4, 2, 8]
                               │
                  ┌────────────┴────────────┐
                  ▼                         ▼
             [3, 1, 7]                  [4, 2, 8]
                  │                         │
             ┌────┴────┐               ┌────┴────┐
             ▼         ▼               ▼         ▼
           [3,1]      [7]            [4,2]      [8]
             │         │               │         │
        min=1,max=3  min=7,max=7  min=2,max=4  min=8,max=8
             │         │               │         │
             └────┬────┘               └────┬────┘
                  ▼                         ▼
             min=1,max=7               min=2,max=8
                  │                         │
                  └───────────┬─────────────┘
                              ▼
                         min=1, max=8
    """
    # ==================== BASE CASES ====================

    # TODO: Base Case 1 - Single element
    # When low == high, we have exactly one element
    # Return that element as both min and max
    # if low == high:
    #     return (arr[low], arr[low])
    if low == high:
        return (arr[low], arr[low])

    # TODO: Base Case 2 - Two elements
    # When high == low + 1, we have exactly two elements
    # Compare them and return (smaller, larger)
    # if high == low + 1:
    #     if arr[low] < arr[high]:
    #         return (arr[low], arr[high])
    #     else:
    #         return (arr[high], arr[low])
    if high == low + 1:
        if arr[low] < arr[high]:
            return (arr[low], arr[high])
        else:
            return (arr[high], arr[low])

    # ==================== DIVIDE ====================

    # TODO: Calculate midpoint
    # mid = (low + high) // 2
    mid = low + (high - low) // 2

    # ==================== CONQUER ====================

    # TODO: Recursively find min/max of left half
    # left_min, left_max = _find_min_max_recursive(arr, low, mid)
    left_min, left_max = _find_min_max_recursive(arr, low, mid)

    # TODO: Recursively find min/max of right half
    # right_min, right_max = _find_min_max_recursive(arr, mid + 1, high)
    right_min, right_max = _find_min_max_recursive(arr, mid + 1, high)

    # ==================== COMBINE ====================

    # TODO: Compare mins from both halves (don't use built-in min())
    # if left_min < right_min:
    #     overall_min = left_min
    # else:
    #     overall_min = right_min
    if left_min < right_min:
        overall_min = left_min
    else:
        overall_min = right_min

    # TODO: Compare maxs from both halves (don't use built-in max())
    # if left_max > right_max:
    #     overall_max = left_max
    # else:
    #     overall_max = right_max
    if left_max > right_max:
        overall_max = left_max
    else:
        overall_max = right_max

    # TODO: Return combined result
    # return (overall_min, overall_max)
    return (overall_min, overall_max)


# ============== COMPLEXITY ANALYSIS ==============

def count_comparisons(n: int) -> dict:
    """
    Calculate theoretical comparison counts for different approaches.

    Args:
        n: Array size

    Returns:
        Dictionary with comparison counts for naive and D&C approaches
    """
    naive = 2 * (n - 1)  # Check each element for min AND max
    divide_conquer = (3 * n) // 2 - 2  # D&C optimization
    savings = naive - divide_conquer

    return {
        "array_size": n,
        "naive_comparisons": naive,
        "dc_comparisons": divide_conquer,
        "savings": savings
    }


# ============== TESTING ==============

if __name__ == "__main__":
    print("=" * 60)
    print("TASK 1: Find Min/Max Using Divide and Conquer")
    print("=" * 60)

    # Test cases
    test_cases = [
        ([3, 1, 7, 4, 2, 8], (1, 8), "Normal array"),
        ([5], (5, 5), "Single element"),
        ([9, 3], (3, 9), "Two elements"),
        ([1, 2, 3, 4, 5], (1, 5), "Already sorted"),
        ([5, 4, 3, 2, 1], (1, 5), "Reverse sorted"),
        ([7, 7, 7, 7], (7, 7), "All same"),
        ([-5, 3, -10, 8, 0], (-10, 8), "With negatives"),
    ]

    print("\n--- Test Cases ---")
    for arr, expected, description in test_cases:
        result = find_min_max(arr)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {description}: {arr}")
        print(f"    Result: {result}, Expected: {expected} [{status}]")

    # Complexity comparison
    print("\n--- Comparison Count Analysis ---")
    print(f"{'n':<8} {'Naive (2n-2)':<15} {'D&C (3n/2-2)':<15} {'Savings':<10}")
    print("-" * 48)
    for n in [8, 16, 32, 64, 100]:
        stats = count_comparisons(n)
        print(f"{n:<8} {stats['naive_comparisons']:<15} {stats['dc_comparisons']:<15} {stats['savings']:<10}")

    print("\n" + "=" * 60)
    print("Algorithm Visualization:")
    print("=" * 60)
    print("""
    Array: [3, 1, 7, 4, 2, 8]

                        [3, 1, 7, 4, 2, 8]
                               │
                  ┌────────────┴────────────┐
                  ▼                         ▼
             [3, 1, 7]                  [4, 2, 8]
                  │                         │
             ┌────┴────┐               ┌────┴────┐
             ▼         ▼               ▼         ▼
           [3,1]      [7]            [4,2]      [8]
             │         │               │         │
        min=1,max=3  min=7,max=7  min=2,max=4  min=8,max=8
             │         │               │         │
             └────┬────┘               └────┬────┘
                  ▼                         ▼
             min=1,max=7               min=2,max=8
                  │                         │
                  └───────────┬─────────────┘
                              ▼
                         min=1, max=8 ✓
    """)
