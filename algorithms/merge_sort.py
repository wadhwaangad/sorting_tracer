def merge_sort(arr):
    a = arr.copy()
    trace = []
    
    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]
    
    def merge(left_start, mid, right_end):
        left = a[left_start:mid + 1]
        right = a[mid + 1:right_end + 1]
        
        i = j = 0
        k = left_start
        
        while i < len(left) and j < len(right):
            step[0] += 1
            comparisons[0] += 1
            trace.append({
                "step": step[0],
                "op": "compare",
                "j": left_start + i,
                "k": mid + 1 + j,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })
            
            if left[i] <= right[j]:
                a[k] = left[i]
                writes[0] += 1
                
                step[0] += 1
                trace.append({
                    "step": step[0],
                    "op": "write",
                    "j": k,
                    "k": None,
                    "comparisons_so_far": comparisons[0],
                    "writes_so_far": writes[0],
                    "pass": pass_num[0],
                    "array_state": a.copy()
                })
                i += 1
            else:
                a[k] = right[j]
                writes[0] += 1
                
                step[0] += 1
                trace.append({
                    "step": step[0],
                    "op": "write",
                    "j": k,
                    "k": None,
                    "comparisons_so_far": comparisons[0],
                    "writes_so_far": writes[0],
                    "pass": pass_num[0],
                    "array_state": a.copy()
                })
                j += 1
            k += 1
        
        while i < len(left):
            a[k] = left[i]
            writes[0] += 1
            
            step[0] += 1
            trace.append({
                "step": step[0],
                "op": "write",
                "j": k,
                "k": None,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })
            i += 1
            k += 1
        
        while j < len(right):
            a[k] = right[j]
            writes[0] += 1
            
            step[0] += 1
            trace.append({
                "step": step[0],
                "op": "write",
                "j": k,
                "k": None,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })
            j += 1
            k += 1
    
    def merge_sort_helper(left, right):
        if left < right:
            mid = (left + right) // 2
            pass_num[0] += 1
            
            merge_sort_helper(left, mid)
            merge_sort_helper(mid + 1, right)
            merge(left, mid, right)
    
    merge_sort_helper(0, len(a) - 1)
    return a, trace
