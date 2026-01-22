def heap_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    n = len(a)
    pass_num = 0

    def heapify(n, i):
        nonlocal step, comparisons, writes, pass_num
        
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n:
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": left,
                "k": largest,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })
            
            if a[left] > a[largest]:
                largest = left

        if right < n:
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": right,
                "k": largest,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })
            
            if a[right] > a[largest]:
                largest = right

        if largest != i:
            a[i], a[largest] = a[largest], a[i]
            writes += 2

            step += 1
            trace.append({
                "step": step,
                "op": "swap",
                "j": i,
                "k": largest,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            heapify(n, largest)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        pass_num += 1
        heapify(n, i)

    # Extract elements from heap
    for i in range(n - 1, 0, -1):
        pass_num += 1
        a[i], a[0] = a[0], a[i]
        writes += 2

        step += 1
        trace.append({
            "step": step,
            "op": "swap",
            "j": 0,
            "k": i,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": a.copy()
        })

        heapify(i, 0)

    return a, trace
