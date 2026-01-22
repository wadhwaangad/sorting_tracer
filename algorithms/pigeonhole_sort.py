def pigeonhole_sort(arr):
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
    size = max_val - min_val + 1

    holes = [[] for _ in range(size)]

    # Place elements in pigeonholes
    for i in range(len(a)):
        holes[a[i] - min_val].append(a[i])
        step += 1
        trace.append({
            "step": step,
            "op": "distribute",
            "j": i,
            "k": a[i] - min_val,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": a.copy()
        })

    # Collect elements from pigeonholes
    index = 0
    for i in range(size):
        for j in range(len(holes[i])):
            a[index] = holes[i][j]
            writes += 1
            step += 1
            trace.append({
                "step": step,
                "op": "write",
                "j": index,
                "k": None,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })
            index += 1

    return a, trace
