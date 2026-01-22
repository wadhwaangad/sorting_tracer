def bucket_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0

    if len(a) == 0:
        return a, trace

    # Create buckets
    max_val = max(a)
    min_val = min(a)
    bucket_range = (max_val - min_val) / len(a) if len(a) > 0 else 1
    bucket_count = len(a)
    buckets = [[] for _ in range(bucket_count)]

    # Distribute elements into buckets
    for i in range(len(a)):
        if bucket_range == 0:
            index = 0
        else:
            index = int((a[i] - min_val) / bucket_range)
            if index >= bucket_count:
                index = bucket_count - 1
        
        buckets[index].append(a[i])
        step += 1
        trace.append({
            "step": step,
            "op": "distribute",
            "j": i,
            "k": index,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": a.copy()
        })

    # Sort individual buckets and merge
    index = 0
    for i in range(bucket_count):
        pass_num += 1
        # Simple insertion sort for each bucket
        bucket = buckets[i]
        for j in range(1, len(bucket)):
            key = bucket[j]
            k = j - 1
            while k >= 0:
                step += 1
                comparisons += 1
                trace.append({
                    "step": step,
                    "op": "compare",
                    "j": k,
                    "k": k + 1,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })
                
                if bucket[k] > key:
                    bucket[k + 1] = bucket[k]
                    k -= 1
                else:
                    break
            bucket[k + 1] = key

        # Copy bucket to array
        for j in range(len(bucket)):
            a[index] = bucket[j]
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
