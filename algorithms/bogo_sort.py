import random

def bogo_sort(arr):
    a = arr.copy()
    trace = []

    step = 0
    comparisons = 0
    writes = 0
    pass_num = 0
    n = len(a)

    def is_sorted():
        nonlocal step, comparisons
        for i in range(n - 1):
            step += 1
            comparisons += 1
            trace.append({
                "step": step,
                "op": "compare",
                "j": i,
                "k": i + 1,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

            if a[i] > a[i + 1]:
                return False
        return True

    # Limit iterations to prevent infinite loop
    max_iterations = 10000
    iterations = 0

    while not is_sorted() and iterations < max_iterations:
        pass_num += 1
        iterations += 1

        # Shuffle
        for i in range(n):
            j = random.randint(0, n - 1)
            a[i], a[j] = a[j], a[i]
            writes += 2

            step += 1
            trace.append({
                "step": step,
                "op": "shuffle",
                "j": i,
                "k": j,
                "comparisons_so_far": comparisons,
                "writes_so_far": writes,
                "pass": pass_num,
                "array_state": a.copy()
            })

    return a, trace
