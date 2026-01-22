def insertion_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    for i in range(1,n):
        key = a[i]
        j = i-1

        while j>=0:
            step+=1
            comparisons+=1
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
            if a[j] > key:
                a[j + 1] = a[j]
                writes += 1

                step += 1
                trace.append({
                    "step": step,
                    "op": "write",
                    "j": j,
                    "k": j + 1,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": i,
                    "array_state": a.copy()
                })
                j -= 1
            else:
                break

        a[j + 1] = key
        writes += 1

        step += 1
        trace.append({
            "step": step,
            "op": "write",
            "j": j + 1,
            "k": None,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": i,
            "array_state": a.copy()
        })

    return a, trace

            


    