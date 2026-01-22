def patience_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0

    if len(a) == 0:
        return a, trace

    piles = []

    # Create piles
    for i in range(len(a)):
        pass_num += 1
        new_pile = True

        for j in range(len(piles)):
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
                "array_state": a.copy()
            })

            if piles[j][-1] >= a[i]:
                piles[j].append(a[i])
                writes += 1

                step += 1
                trace.append({
                    "step": step,
                    "op": "write",
                    "j": j,
                    "k": None,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": a.copy()
                })

                new_pile = False
                break

        if new_pile:
            piles.append([a[i]])
            writes += 1

            step += 1
            trace.append({
                "step": step,
                "op": "new_pile",
                "j": len(piles) - 1,
                "k": None,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

    # Merge piles
    result = []
    while any(piles):
        min_val = float('inf')
        min_pile = -1

        for i in range(len(piles)):
            if piles[i]:
                step += 1
                comparisons += 1
                trace.append({
                    "step": step,
                    "op": "compare",
                    "j": i,
                    "k": min_pile,
                    "comparisons_so_far": comparisons,
                    "writes_so_far": writes,
                    "pass": pass_num,
                    "array_state": result.copy() if result else []
                })

                if piles[i][-1] < min_val:
                    min_val = piles[i][-1]
                    min_pile = i

        if min_pile >= 0:
            result.append(piles[min_pile].pop())
            writes += 1

            step += 1
            trace.append({
                "step": step,
                "op": "merge",
                "j": min_pile,
                "k": None,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": result.copy()
            })

    return result, trace
