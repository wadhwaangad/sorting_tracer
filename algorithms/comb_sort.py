def comb_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    gap = n
    shrink = 1.3
    swapped = True
    pass_num = 0

    while gap > 1 or swapped:
        gap = int(gap / shrink)
        if gap < 1:
            gap = 1

        swapped = False

        for i in range(n - gap):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": i,
                "k": i + gap,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            if a[i] > a[i + gap]:
                a[i], a[i + gap] = a[i + gap], a[i]
                writes += 2
                swapped = True

                step += 1
                trace.append({
                    "step": step,
                    "op": "swap",
                    "j": i,
                    "k": i + gap,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })

        pass_num += 1

    return a, trace
