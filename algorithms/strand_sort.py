def strand_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0

    if len(a) == 0:
        return a, trace

    result = []

    while len(a) > 0:
        pass_num += 1
        sublist = [a.pop(0)]
        writes += 1

        step += 1
        trace.append({
            "step": step,
            "op": "extract",
            "j": 0,
            "k": None,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": a.copy()
        })

        i = 0
        while i < len(a):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": len(sublist) - 1,
                "k": i,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            if a[i] >= sublist[-1]:
                sublist.append(a.pop(i))
                writes += 1

                step += 1
                trace.append({
                    "step": step,
                    "op": "extract",
                    "j": i,
                    "k": None,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })
            else:
                i += 1

        # Merge sublist with result
        merged = []
        i = j = 0

        while i < len(result) and j < len(sublist):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": i,
                "k": j,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": result + sublist
            })

            if result[i] <= sublist[j]:
                merged.append(result[i])
                i += 1
            else:
                merged.append(sublist[j])
                j += 1

            writes += 1

        merged.extend(result[i:])
        merged.extend(sublist[j:])
        result = merged

    # Reconstruct array
    for i in range(len(result)):
        if i < len(arr):
            arr[i] = result[i]

    return result, trace
