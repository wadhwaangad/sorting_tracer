def library_sort(arr):
    # Simplified library sort implementation
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0
    n = len(a)

    if n <= 1:
        return a, trace

    # Create gaps
    epsilon = 1
    library_size = n * (1 + epsilon)
    library = [None] * int(library_size)

    # Insert first element
    library[0] = a[0]
    writes += 1

    step += 1
    trace.append({
        "step": step,
        "op": "write",
        "j": 0,
        "k": None,
        "comparisons_so_far": comparisons,
        "writes_so_far": writes,
        "pass": pass_num,
        "array_state": [x for x in library if x is not None]
    })

    # Insert remaining elements
    for i in range(1, n):
        pass_num += 1

        # Binary search for position
        left, right = 0, i - 1
        pos = 0

        while left <= right:
            mid = (left + right) // 2
            
            if library[mid] is not None:
                step += 1
                comparisons += 1
                trace.append({
                    "step": step,
                    "op": "compare",
                    "j": mid,
                    "k": i,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": [x for x in library if x is not None]
                })

                if library[mid] < a[i]:
                    left = mid + 1
                    pos = left
                else:
                    right = mid - 1
            else:
                left = mid + 1

        # Insert element
        if library[pos] is None:
            library[pos] = a[i]
        else:
            # Shift elements
            j = i
            while j > pos and library[j] is None:
                j -= 1

            while j > pos:
                library[j] = library[j - 1]
                writes += 1
                step += 1
                trace.append({
                    "step": step,
                    "op": "write",
                    "j": j,
                    "k": j - 1,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": [x for x in library if x is not None]
                })
                j -= 1

            library[pos] = a[i]

        writes += 1
        step += 1
        trace.append({
            "step": step,
            "op": "insert",
            "j": pos,
            "k": None,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": [x for x in library if x is not None]
        })

    # Extract sorted elements
    result = [x for x in library if x is not None]
    return result, trace
