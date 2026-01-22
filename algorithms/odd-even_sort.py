def odd_even_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    sorted_flag = False
    pass_num = 0

    while not sorted_flag:
        sorted_flag = True

        # Odd phase
        for i in range(1, n - 1, 2):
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
                sorted_flag = False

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

        # Even phase
        for i in range(0, n - 1, 2):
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
                sorted_flag = False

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

        pass_num += 1

    return a, trace
