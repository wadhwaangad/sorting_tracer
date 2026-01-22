def cocktail_shaker_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    start = 0
    end = n - 1
    swapped = True
    pass_num = 0

    while swapped:
        swapped = False

        # Forward pass
        for i in range(start, end):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": i,
                "k": i + 1,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                writes += 2
                swapped = True

                step += 1
                trace.append({
                    "step": step,
                    "op": "swap",
                    "j": i,
                    "k": i + 1,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })

        if not swapped:
            break

        end -= 1
        swapped = False

        # Backward pass
        for i in range(end - 1, start - 1, -1):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": i,
                "k": i + 1,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                writes += 2
                swapped = True

                step += 1
                trace.append({
                    "step": step,
                    "op": "swap",
                    "j": i,
                    "k": i + 1,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })

        start += 1
        pass_num += 1

    return a, trace
