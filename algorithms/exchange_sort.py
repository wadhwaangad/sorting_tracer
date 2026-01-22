def exchange_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    for i in range(n - 1):
        for j in range(i + 1, n):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": i,
                "k": j,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": i,
                "array_state": a.copy()
            })

            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
                writes += 2

                step += 1
                trace.append({
                    "step": step,
                    "op": "swap",
                    "j": i,
                    "k": j,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": i,
                    "array_state": a.copy()
                })

    return a, trace
