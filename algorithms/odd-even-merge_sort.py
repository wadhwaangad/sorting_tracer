def odd_even_merge_sort(arr):
    a = arr.copy()
    trace = []
    
    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]
    
    def compare_and_swap(i, j):
        if i < len(a) and j < len(a):
            step[0] += 1
            comparisons[0] += 1
            trace.append({
                "step": step[0],
                "op": "compare",
                "j": i,
                "k": j,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })
            
            if a[i] > a[j]:
                a[i], a[j] = a[j], a[i]
                writes[0] += 2
                
                step[0] += 1
                trace.append({
                    "step": step[0],
                    "op": "swap",
                    "j": i,
                    "k": j,
                    "comparisons_so_far": comparisons[0],
                    "writes_so_far": writes[0],
                    "pass": pass_num[0],
                    "array_state": a.copy()
                })
    
    def odd_even_merge(lo, n, r):
        step_size = r * 2
        if step_size < n:
            odd_even_merge(lo, n, step_size)
            odd_even_merge(lo + r, n, step_size)
            for i in range(lo + r, lo + n - r, step_size):
                compare_and_swap(i, i + r)
        else:
            compare_and_swap(lo, lo + r)
    
    def odd_even_merge_sort_helper(lo, n):
        if n > 1:
            pass_num[0] += 1
            m = n // 2
            odd_even_merge_sort_helper(lo, m)
            odd_even_merge_sort_helper(lo + m, n - m)
            odd_even_merge(lo, n, 1)
    
    # Pad to power of 2 if needed
    n = len(a)
    power_of_2 = 1
    while power_of_2 < n:
        power_of_2 *= 2
    
    odd_even_merge_sort_helper(0, n)
    return a, trace
