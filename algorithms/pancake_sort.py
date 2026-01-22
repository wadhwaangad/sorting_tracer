def pancake_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)

    def flip(k):
        nonlocal step, writes
        left = 0
        while left < k:
            a[left], a[k] = a[k], a[left]
            writes += 2

            step += 1
            trace.append({
                "step": step,
                "op": "swap",
                "j": left,
                "k": k,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": n - k,
                "array_state": a.copy()
            })

            left += 1
            k -= 1

    for curr_size in range(n, 1, -1):
        # Find max element in current array
        max_idx = 0
        for i in range(curr_size):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": max_idx,
                "k": i,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": n - curr_size,
                "array_state": a.copy()
            })

            if a[i] > a[max_idx]:
                max_idx = i

        # Move max to end
        if max_idx != curr_size - 1:
            # Flip to bring max to front
            if max_idx != 0:
                flip(max_idx)
            # Flip to bring max to correct position
            flip(curr_size - 1)

    return a, trace
