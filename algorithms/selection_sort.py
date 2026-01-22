def selection_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    for i in range(n):
        min_idx = i

        for j in range(i + 1, n):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": min_idx,
                "k": j,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": i,
                "array_state": a.copy()
            })

            if a[j] < a[min_idx]:
                min_idx = j

        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
            writes += 2

            step += 1
            trace.append({
                "step": step,
                "op": "swap",
                "j": i,
                "k": min_idx,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": i,
                "array_state": a.copy()
            })

    return a, trace
    


