def shell_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    gap = n // 2
    pass_num = 0

    while gap > 0:
        for i in range(gap, n):
            temp = a[i]
            j = i

            while j >= gap:
                step += 1
                comparisons += 1
                trace.append({
                    "step": step,
                    "op": "compare",
                    "j": j - gap,
                    "k": j,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })

                if a[j - gap] > temp:
                    a[j] = a[j - gap]
                    writes += 1

                    step += 1
                    trace.append({
                        "step": step,
                        "op": "write",
                        "j": j - gap,
                        "k": j,
                        "comparisons_so_far": comparisons,
                        "writes_so_far": writes,
                        "pass": pass_num,
                        "array_state": a.copy()
                    })

                    j -= gap
                else:
                    break

            a[j] = temp
            writes += 1

            step += 1
            trace.append({
                "step": step,
                "op": "write",
                "j": j,
                "k": None,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

        gap //= 2
        pass_num += 1

    return a, trace
