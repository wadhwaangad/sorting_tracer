def cycle_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    for cycle_start in range(n - 1):
        item = a[cycle_start]
        pos = cycle_start

        # Find position
        for i in range(cycle_start + 1, n):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": cycle_start,
                "k": i,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": cycle_start,
                "array_state": a.copy()
            })

            if a[i] < item:
                pos += 1

        if pos == cycle_start:
            continue

        # Skip duplicates
        while item == a[pos]:
            pos += 1

        # Put item to correct position
        a[pos], item = item, a[pos]
        writes += 2

        step += 1
        trace.append({
            "step": step,
            "op": "swap",
            "j": cycle_start,
            "k": pos,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": cycle_start,
            "array_state": a.copy()
        })

        # Rotate rest
        while pos != cycle_start:
            pos = cycle_start

            for i in range(cycle_start + 1, n):
                step += 1
                comparisons += 1
                trace.append({
                    "step": step,
                    "op": "compare",
                    "j": cycle_start,
                    "k": i,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": cycle_start,
                    "array_state": a.copy()
                })

                if a[i] < item:
                    pos += 1

            while item == a[pos]:
                pos += 1

            a[pos], item = item, a[pos]
            writes += 2

            step += 1
            trace.append({
                "step": step,
                "op": "swap",
                "j": cycle_start,
                "k": pos,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": cycle_start,
                "array_state": a.copy()
            })

    return a, trace
