def smooth_sort(arr):
    # Simplified smooth sort - uses heap-like structure
    a = arr.copy()
    trace = []

    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]

    def sift(start, end):
        root = start

        while True:
            child = 2 * root + 1

            if child > end:
                break

            step[0] += 1
            comparisons[0] += 1
            trace.append({
                "step": step[0],
                "op": "compare",
                "j": root,
                "k": child,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })

            if child + 1 <= end:
                step[0] += 1
                comparisons[0] += 1
                trace.append({
                    "step": step[0],
                    "op": "compare",
                    "j": child,
                    "k": child + 1,
                    "comparisons_so_far": comparisons[0],
                    "writes_so_far": writes[0],
                    "pass": pass_num[0],
                    "array_state": a.copy()
                })

                if a[child] < a[child + 1]:
                    child += 1

            step[0] += 1
            comparisons[0] += 1
            trace.append({
                "step": step[0],
                "op": "compare",
                "j": root,
                "k": child,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })

            if a[root] < a[child]:
                a[root], a[child] = a[child], a[root]
                writes[0] += 2

                step[0] += 1
                trace.append({
                    "step": step[0],
                    "op": "swap",
                    "j": root,
                    "k": child,
                    "comparisons_so_far": comparisons[0],
                    "writes_so_far": writes[0],
                    "pass": pass_num[0],
                    "array_state": a.copy()
                })

                root = child
            else:
                break

    n = len(a)

    # Build heap
    for start in range((n - 2) // 2, -1, -1):
        pass_num[0] += 1
        sift(start, n - 1)

    # Extract elements
    for end in range(n - 1, 0, -1):
        pass_num[0] += 1
        a[0], a[end] = a[end], a[0]
        writes[0] += 2

        step[0] += 1
        trace.append({
            "step": step[0],
            "op": "swap",
            "j": 0,
            "k": end,
            "comparisons_so_far": comparisons[0],
            "writes_so_far": writes[0],
            "pass": pass_num[0],
            "array_state": a.copy()
        })

        sift(0, end - 1)

    return a, trace
