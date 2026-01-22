def quick_sort(arr):
    a = arr.copy()
    trace = []
    
    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]
    
    def partition(low, high):
        pivot = a[high]
        i = low - 1
        
        for j in range(low, high):
            step[0] += 1
            comparisons[0] += 1
            trace.append({
                "step": step[0],
                "op": "compare",
                "j": j,
                "k": high,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })
            
            if a[j] <= pivot:
                i += 1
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
        
        a[i + 1], a[high] = a[high], a[i + 1]
        writes[0] += 2
        
        step[0] += 1
        trace.append({
            "step": step[0],
            "op": "swap",
            "j": i + 1,
            "k": high,
            "comparisons_so_far": comparisons[0],
            "writes_so_far": writes[0],
            "pass": pass_num[0],
            "array_state": a.copy()
        })
        
        return i + 1
    
    def quick_sort_helper(low, high):
        if low < high:
            pass_num[0] += 1
            pi = partition(low, high)
            quick_sort_helper(low, pi - 1)
            quick_sort_helper(pi + 1, high)
    
    quick_sort_helper(0, len(a) - 1)
    return a, trace
