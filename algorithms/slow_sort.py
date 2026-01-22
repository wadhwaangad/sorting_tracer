def slow_sort(arr):
    a = arr.copy()
    trace = []

    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]

    def slow_sort_helper(i, j):
        if i >= j:
            return

        m = (i + j) // 2
        pass_num[0] += 1

        slow_sort_helper(i, m)
        slow_sort_helper(m + 1, j)

        step[0] += 1
        comparisons[0] += 1
        trace.append({
            "step": step[0],
            "op": "compare",
            "j": m,
            "k": j,
            "comparisons_so_far": comparisons[0],
            "writes_so_far": writes[0],
            "pass": pass_num[0],
            "array_state": a.copy()
        })

        if a[m] > a[j]:
            a[m], a[j] = a[j], a[m]
            writes[0] += 2

            step[0] += 1
            trace.append({
                "step": step[0],
                "op": "swap",
                "j": m,
                "k": j,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })

        slow_sort_helper(i, j - 1)

    slow_sort_helper(0, len(a) - 1)
    return a, trace
