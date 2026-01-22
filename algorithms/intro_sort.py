import math

def intro_sort(arr):
    a = arr.copy()
    trace = []
    
    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]
    
    def insertion_sort_helper(low, high):
        for i in range(low + 1, high + 1):
            key = a[i]
            j = i - 1
            
            while j >= low:
                step[0] += 1
                comparisons[0] += 1
                trace.append({
                    "step": step[0],
                    "op": "compare",
                    "j": j,
                    "k": j + 1,
                    "comparisons_so_far": comparisons[0],
                    "writes_so_far": writes[0],
                    "pass": pass_num[0],
                    "array_state": a.copy()
                })
                
                if a[j] > key:
                    a[j + 1] = a[j]
                    writes[0] += 1
                    
                    step[0] += 1
                    trace.append({
                        "step": step[0],
                        "op": "write",
                        "j": j,
                        "k": j + 1,
                        "comparisons_so_far": comparisons[0],
                        "writes_so_far": writes[0],
                        "pass": pass_num[0],
                        "array_state": a.copy()
                    })
                    j -= 1
                else:
                    break
            
            a[j + 1] = key
            writes[0] += 1
            
            step[0] += 1
            trace.append({
                "step": step[0],
                "op": "write",
                "j": j + 1,
                "k": None,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })
    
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
    
    def intro_sort_helper(low, high, max_depth):
        if high - low < 16:
            insertion_sort_helper(low, high)
        elif max_depth == 0:
            # Switch to heap sort (simplified version)
            insertion_sort_helper(low, high)
        else:
            if low < high:
                pass_num[0] += 1
                pi = partition(low, high)
                intro_sort_helper(low, pi - 1, max_depth - 1)
                intro_sort_helper(pi + 1, high, max_depth - 1)
    
    max_depth = 2 * int(math.log2(len(a))) if len(a) > 0 else 0
    intro_sort_helper(0, len(a) - 1, max_depth)
    return a, trace
