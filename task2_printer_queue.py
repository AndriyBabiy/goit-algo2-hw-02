"""
HW02 Task 2: Optimization of the 3D Printer Queue (60 points)

Problem: Develop a program to optimize the 3D printing job queue, taking into
account priorities and printer constraints. The printer can print multiple
models simultaneously (batching).

Algorithm: Greedy
- Time Complexity: O(n log n) - dominated by sorting
- Space Complexity: O(n) - storing converted jobs

Key Insight: When jobs print SIMULTANEOUSLY in a batch:
    Batch with Job A (60 min) and Job B (90 min):
    Batch Time = max(60, 90) = 90 minutes (NOT 150!)

Priority Levels:
    Priority 1 = Highest (Diploma/Thesis work)
    Priority 2 = Medium (Laboratory work)
    Priority 3 = Lowest (Personal projects)

Requirements:
1. Determine batch priorities - Higher priority jobs first
2. Group models for simultaneous printing - Batching
3. Check volume and quantity restrictions - Constraints
4. Calculate total printing time - Sum of batch max times
5. Return optimal printing order - List of job IDs

Acceptance Criteria:
- Tasks with higher priorities executed earlier (10 pts)
- Maximum number of models respects max_items (10 pts)
- Aggregated volume respects max_volume (10 pts)
- Different priorities handled correctly (10 pts)
- Total time calculated properly (10 pts)
- Output in correct format (5 pts)
- Uses @dataclass for data structures (5 pts)
"""

from dataclasses import dataclass
from typing import List, Dict


@dataclass
class PrintJob:
    """
    Represents a 3D printing job.

    Attributes:
        id: Unique identifier for the job (e.g., "M1", "M2")
        volume: Volume of the model in cm³
        priority: Priority level (1=highest, 2=medium, 3=lowest)
        print_time: Printing time in minutes
    """
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    """
    Represents the printer's physical constraints.

    Attributes:
        max_volume: Maximum total volume per batch (cm³)
        max_items: Maximum number of items per batch
    """
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Optimizes the 3D printing queue using a greedy algorithm.

    The algorithm:
    1. Converts input dicts to dataclass objects
    2. Sorts jobs by priority (ascending: 1 before 2 before 3)
    3. Batches jobs respecting volume and item count constraints
    4. Calculates total time as sum of max print times per batch

    Args:
        print_jobs: List of job dictionaries with keys:
            - 'id': str (unique identifier)
            - 'volume': int (volume in cm³)
            - 'priority': int (1, 2, or 3)
            - 'print_time': int (time in minutes, > 0)

        constraints: Dictionary with keys:
            - 'max_volume': float (maximum volume per batch)
            - 'max_items': int (maximum items per batch)

    Returns:
        Dictionary with keys:
            - 'print_order': List of job IDs in execution order
            - 'total_time': Total printing time in minutes

    Example:
        >>> jobs = [
        ...     {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        ...     {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        ...     {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
        ... ]
        >>> constraints = {"max_volume": 300, "max_items": 2}
        >>> optimize_printing(jobs, constraints)
        {'print_order': ['M2', 'M1', 'M3'], 'total_time': 270}

    Algorithm walkthrough for example above:
        Step 1: Sort by priority
            Before: [M1(P2), M2(P1), M3(P3)]
            After:  [M2(P1), M1(P2), M3(P3)]

        Step 2: Batch formation
            Process M2 (P1, vol=150):
                Batch 1: [M2] | volume=150/300 | items=1/2

            Process M1 (P2, vol=100):
                Can fit? 150+100=250 ≤ 300 ✓ AND 1+1=2 ≤ 2 ✓
                Batch 1: [M2, M1] | volume=250/300 | items=2/2

            Process M3 (P3, vol=120):
                Can fit? 250+120=370 > 300 ✗
                Close Batch 1: time = max(90, 120) = 120
                Batch 2: [M3] | volume=120/300 | items=1/2

            Close Batch 2: time = 150

        Step 3: Calculate result
            Print Order: [M2, M1, M3]
            Total Time: 120 + 150 = 270
    """
    # ==================== STEP 1: CONVERT INPUT ====================

    # TODO: Convert constraints dict to PrinterConstraints dataclass
    # printer = PrinterConstraints(**constraints)
    printer = PrinterConstraints(**constraints)

    # TODO: Convert list of dicts to list of PrintJob dataclass objects
    # jobs = [PrintJob(**job) for job in print_jobs]
    jobs = [PrintJob(**job) for job in print_jobs]

    # ==================== STEP 2: SORT BY PRIORITY ====================

    # TODO: Sort jobs by priority (ascending: 1 comes first, then 2, then 3)
    # Note: Priority 1 is HIGHEST, so we sort ascending
    # jobs.sort(key=lambda x: x.priority)
    jobs.sort(key=lambda x: x.priority)

    # ==================== STEP 3: BATCH FORMATION ====================

    # TODO: Initialize tracking variables
    # print_order = []      # Final order of job IDs
    # total_time = 0        # Total printing time
    # current_batch = []    # Jobs in current batch
    # current_volume = 0    # Total volume in current batch
    print_order = []
    total_time = 0
    current_batch = []
    current_volume = 0

    # TODO: Process each job in priority order
    # for job in jobs:
    #     # Check if job fits in current batch
    #     can_fit_volume = current_volume + job.volume <= printer.max_volume
    #     can_fit_count = len(current_batch) < printer.max_items
    #
    #     if can_fit_volume and can_fit_count:
    #         # Add to current batch
    #         current_batch.append(job)
    #         current_volume += job.volume
    #     else:
    #         # Close current batch (if not empty)
    #         if current_batch:
    #             # Batch time = max print time (parallel printing!)
    #             batch_time = max(j.print_time for j in current_batch)
    #             total_time += batch_time
    #             # Add job IDs to print order
    #             print_order.extend(j.id for j in current_batch)
    #
    #         # Start new batch with current job
    #         current_batch = [job]
    #         current_volume = job.volume
    for job in jobs:
        can_fit_volume = current_volume + job.volume <= printer.max_volume
        can_fit_count = len(current_batch) < printer.max_items
        if can_fit_volume and can_fit_count:
            current_batch.append(job)
            current_volume += job.volume
        else:
            if current_batch:
                batch_time = max(j.print_time for j in current_batch)
                total_time += batch_time
                print_order.extend(j.id for j in current_batch)
            current_batch = [job]
            current_volume = job.volume

    # ==================== STEP 4: CLOSE FINAL BATCH ====================

    # TODO: Don't forget to close the last batch!
    # if current_batch:
    #     batch_time = max(j.print_time for j in current_batch)
    #     total_time += batch_time
    #     print_order.extend(j.id for j in current_batch)
    if current_batch:
        batch_time = max(j.print_time for j in current_batch)
        total_time += batch_time
        print_order.extend(j.id for j in current_batch) 
    current_batch = [job]
    current_volume = job.volume

    # ==================== STEP 5: RETURN RESULT ====================

    # TODO: Return result in expected format
    return {
        "print_order": print_order,
        "total_time": total_time
    }


def visualize_batching(print_jobs: List[Dict], constraints: Dict) -> None:
    """
    Visualize the batching process step by step.

    This is a helper function for debugging and understanding.
    """
    printer = PrinterConstraints(**constraints)
    jobs = [PrintJob(**job) for job in print_jobs]
    jobs.sort(key=lambda x: x.priority)

    print(f"\nConstraints: max_volume={printer.max_volume}, max_items={printer.max_items}")
    print(f"Jobs sorted by priority: {[(j.id, f'P{j.priority}', f'V{j.volume}') for j in jobs]}")
    print("\n--- Batching Process ---")

    batch_num = 1
    current_batch = []
    current_volume = 0
    total_time = 0

    for job in jobs:
        can_fit_volume = current_volume + job.volume <= printer.max_volume
        can_fit_count = len(current_batch) < printer.max_items

        print(f"\nProcessing {job.id} (P{job.priority}, V={job.volume}, T={job.print_time}):")
        print(f"  Current batch: {[j.id for j in current_batch]} | volume={current_volume}/{printer.max_volume}")
        print(f"  Can fit? volume: {current_volume}+{job.volume}={current_volume + job.volume} <= {printer.max_volume} = {can_fit_volume}")
        print(f"          count:  {len(current_batch)}+1={len(current_batch)+1} <= {printer.max_items} = {can_fit_count}")

        if can_fit_volume and can_fit_count:
            current_batch.append(job)
            current_volume += job.volume
            print(f"  -> Added to Batch {batch_num}")
        else:
            if current_batch:
                batch_time = max(j.print_time for j in current_batch)
                total_time += batch_time
                print(f"  -> Closing Batch {batch_num}: time={batch_time} (max of {[j.print_time for j in current_batch]})")
                batch_num += 1

            current_batch = [job]
            current_volume = job.volume
            print(f"  -> Started Batch {batch_num} with {job.id}")

    # Close final batch
    if current_batch:
        batch_time = max(j.print_time for j in current_batch)
        total_time += batch_time
        print(f"\nClosing final Batch {batch_num}: time={batch_time}")

    print(f"\n=== Total Time: {total_time} minutes ===")


# ============== TESTING ==============

if __name__ == "__main__":
    print("=" * 60)
    print("TASK 2: 3D Printer Queue Optimization (Greedy Algorithm)")
    print("=" * 60)

    # Test constraints (same for all tests)
    constraints = {"max_volume": 300, "max_items": 2}

    # Test 1: Same priority
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]
    expected1 = {"print_order": ["M1", "M2", "M3"], "total_time": 270}

    # Test 2: Different priorities
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]
    expected2 = {"print_order": ["M2", "M1", "M3"], "total_time": 270}

    # Test 3: Exceeding limits
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]
    expected3 = {"print_order": ["M1", "M2", "M3"], "total_time": 450}

    # Run tests
    print("\n--- Test Results ---")

    result1 = optimize_printing(test1_jobs, constraints)
    status1 = "PASS" if result1 == expected1 else "FAIL"
    print(f"\nTest 1 (Same priority):")
    print(f"  Result:   {result1}")
    print(f"  Expected: {expected1}")
    print(f"  Status:   [{status1}]")

    result2 = optimize_printing(test2_jobs, constraints)
    status2 = "PASS" if result2 == expected2 else "FAIL"
    print(f"\nTest 2 (Different priorities):")
    print(f"  Result:   {result2}")
    print(f"  Expected: {expected2}")
    print(f"  Status:   [{status2}]")

    result3 = optimize_printing(test3_jobs, constraints)
    status3 = "PASS" if result3 == expected3 else "FAIL"
    print(f"\nTest 3 (Exceeding limits):")
    print(f"  Result:   {result3}")
    print(f"  Expected: {expected3}")
    print(f"  Status:   [{status3}]")

    # Visualization for Test 2
    print("\n" + "=" * 60)
    print("Detailed Visualization for Test 2:")
    print("=" * 60)
    # Uncomment when implementation is complete:
    # visualize_batching(test2_jobs, constraints)

    print("\n" + "=" * 60)
    print("Key Concept: Parallel Printing")
    print("=" * 60)
    print("""
    When jobs print SIMULTANEOUSLY in a batch:

    Batch with Job A (60 min) and Job B (90 min):

    Time 0    ├─────────── Job A ───────────┤
              ├─────────────────── Job B ───────────────────┤
    Time 90                                                  │
                                                        Both Done!

    Batch Time = max(60, 90) = 90 minutes (NOT 150!)

    This is why we use max() for batch time, not sum().
    """)
