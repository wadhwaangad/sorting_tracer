def tournament_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0
    n = len(a)

    if n <= 1:
        return a, trace

    result = []
    indices = list(range(n))

    while indices:
        pass_num += 1

        # Tournament to find minimum
        tournament = indices.copy()

        while len(tournament) > 1:
            next_round = []

            for i in range(0, len(tournament), 2):
                if i + 1 < len(tournament):
                    step += 1
                    comparisons += 1
                    trace.append({
                        "step": step,
                        "op": "compare",
                        "j": tournament[i],
                        "k": tournament[i + 1],
                        "comparisons_so_far": comparisons,
                        "writes_so_far": writes,
                        "pass": pass_num,
                        "array_state": a.copy()
                    })

                    if a[tournament[i]] <= a[tournament[i + 1]]:
                        next_round.append(tournament[i])
                    else:
                        next_round.append(tournament[i + 1])
                else:
                    next_round.append(tournament[i])

            tournament = next_round

        # Winner
        winner_idx = tournament[0]
        result.append(a[winner_idx])
        writes += 1

        step += 1
        trace.append({
            "step": step,
            "op": "extract",
            "j": winner_idx,
            "k": None,
            "comparisons_so_far": comparisons,
            "writes_so_far": writes,
            "pass": pass_num,
            "array_state": result.copy()
        })

        indices.remove(winner_idx)

    return result, trace
