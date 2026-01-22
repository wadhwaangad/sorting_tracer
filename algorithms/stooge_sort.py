def stooge_sort(arr):
    a = arr.copy()
    trace = []

    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]

    def stooge_sort_helper(l, h):
        if l >= h:
            return

        step[0] += 1
        comparisons[0] += 1
        trace.append({
            "step": step[0],
            "op": "compare",
            "j": l,
            "k": h,
            "comparisons_so_far": comparisons[0],
            "writes_so_far": writes[0],
            "pass": pass_num[0],
            "array_state": a.copy()
        })

        if a[l] > a[h]:
            a[l], a[h] = a[h], a[l]
            writes[0] += 2

            step[0] += 1
            trace.append({
                "step": step[0],
                "op": "swap",
                "j": l,
                "k": h,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })

        if h - l + 1 > 2:
            t = (h - l + 1) // 3
            pass_num[0] += 1

            stooge_sort_helper(l, h - t)
            stooge_sort_helper(l + t, h)
            stooge_sort_helper(l, h - t)

    stooge_sort_helper(0, len(a) - 1)
    return a, trace
