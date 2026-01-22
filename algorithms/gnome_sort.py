def gnome_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    index = 0
    pass_num = 0

    while index < n:
        if index == 0:
            index += 1
        else:
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": index - 1,
                "k": index,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            if a[index] >= a[index - 1]:
                index += 1
            else:
                a[index], a[index - 1] = a[index - 1], a[index]
                writes += 2

                step += 1
                trace.append({
                    "step": step,
                    "op": "swap",
                    "j": index - 1,
                    "k": index,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })

                index -= 1

        pass_num += 1

    return a, trace
