def counting_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0

    if len(a) == 0:
        return a, trace

    max_val = max(a)
    min_val = min(a)
    range_size = max_val - min_val + 1

    count = [0] * range_size
    output = [0] * len(a)

    # Count occurrences
    for i in range(len(a)):
        count[a[i] - min_val] += 1
        step += 1
        trace.append({
            "step": step,
            "op": "count",
            "j": i,
            "k": None,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": a.copy()
        })

    # Cumulative count
    for i in range(1, len(count)):
        count[i] += count[i - 1]

    # Build output array
    for i in range(len(a) - 1, -1, -1):
        output[count[a[i] - min_val] - 1] = a[i]
        count[a[i] - min_val] -= 1
        writes += 1

        step += 1
        trace.append({
            "step": step,
            "op": "write",
            "j": count[a[i] - min_val],
            "k": None,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": output.copy()
        })

    # Copy output to original array
    for i in range(len(a)):
        a[i] = output[i]

    return a, trace
