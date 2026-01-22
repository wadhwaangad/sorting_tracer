def spaghetti_sort(arr):
    # Note: Spaghetti sort is a physical sorting algorithm that doesn't translate well to digital
    # We'll implement a simple approximation using counting sort
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0

    if len(a) == 0:
        return a, trace

    # Treat as heights and use counting-like approach
    max_val = max(a)
    min_val = min(a)

    if max_val == min_val:
        return a, trace

    # Count occurrences
    range_size = max_val - min_val + 1
    count = [0] * range_size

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

    # Reconstruct sorted array
    index = 0
    for i in range(range_size):
        for j in range(count[i]):
            a[index] = i + min_val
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
