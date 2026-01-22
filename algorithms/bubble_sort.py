def bubble_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": j,
                "k": j + 1,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": i,
                "array_state": a.copy()
            })

            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                writes += 2
                swapped = True

                step += 1
                trace.append({
                    "step": step,
                    "op": "swap",
                    "j": j,
                    "k": j + 1,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": i,
                    "array_state": a.copy()
                })

        if not swapped:
            break

    return a, trace



    