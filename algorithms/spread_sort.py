def spread_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0

    # Simple implementation using bucket-like distribution
    if len(a) == 0:
        return a, trace

    max_val = max(a)
    min_val = min(a)
    
    if max_val == min_val:
        return a, trace

    # Use radix-like approach
    exp = 1
    while max_val // exp > 0:
        pass_num += 1
        n = len(a)
        output = [0] * n
        count = [0] * 10

        for i in range(n):
            index = (a[i] // exp) % 10
            count[index] += 1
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

        for i in range(1, 10):
            count[i] += count[i - 1]

        for i in range(n - 1, -1, -1):
            index = (a[i] // exp) % 10
            output[count[index] - 1] = a[i]
            count[index] -= 1
            writes += 1

            step += 1
            trace.append({
                "step": step,
                "op": "write",
                "j": count[index],
                "k": None,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": output.copy()
            })

        for i in range(n):
            a[i] = output[i]

        exp *= 10

    return a, trace
