def flash_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0
    n = len(a)

    if n <= 1:
        return a, trace

    m = max(int(0.43 * n), 2)
    l = [0] * m
    
    min_val = min(a)
    max_val = max(a)
    
    if min_val == max_val:
        return a, trace

    # Classify elements
    c1 = (m - 1) / (max_val - min_val)
    
    for i in range(n):
        k = int(c1 * (a[i] - min_val))
        l[k] += 1

    for i in range(1, m):
        l[i] += l[i - 1]

    # Permutation
    move = 0
    j = 0
    k = m - 1

    while move < n - 1:
        while j > l[k] - 1:
            j += 1
            k = int(c1 * (a[j] - min_val))

        flash = a[j]

        while j != l[k]:
            k = int(c1 * (flash - min_val))
            hold = a[l[k] - 1]
            a[l[k] - 1] = flash
            flash = hold
            l[k] -= 1
            move += 1
            writes += 1

            step += 1
            trace.append({
                "step": step,
                "op": "write",
                "j": l[k],
                "k": None,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

    # Insertion sort
    for i in range(1, n):
        key = a[i]
        j = i - 1

        while j >= 0:
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": j,
                "k": j + 1,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            if a[j] > key:
                a[j + 1] = a[j]
                writes += 1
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
            "pass": pass_num,
            "array_state": a.copy()
        })

    return a, trace
