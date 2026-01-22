def block_sort(arr):
    # Block sort (also known as block merge sort) - simplified implementation
    a = arr.copy()
    trace = []

    step = [0]
    comparisons = [0]
    writes = [0]
    pass_num = [0]

    def insertion_sort_helper(left, right):
        for i in range(left + 1, right + 1):
            key = a[i]
            j = i - 1

            while j >= left:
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

    def merge(left, mid, right):
        left_part = a[left:mid + 1]
        right_part = a[mid + 1:right + 1]

        i = j = 0
        k = left

        while i < len(left_part) and j < len(right_part):
            step[0] += 1
            comparisons[0] += 1
            trace.append({
                "step": step[0],
                "op": "compare",
                "j": left + i,
                "k": mid + 1 + j,
                "comparisons_so_far": comparisons[0],
                "writes_so_far": writes[0],
                "pass": pass_num[0],
                "array_state": a.copy()
            })

            if left_part[i] <= right_part[j]:
                a[k] = left_part[i]
                i += 1
            else:
                a[k] = right_part[j]
                j += 1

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

            k += 1

        while i < len(left_part):
            a[k] = left_part[i]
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

        while j < len(right_part):
            a[k] = right_part[j]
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

    n = len(a)
    block_size = 16

    # Sort blocks
    for start in range(0, n, block_size):
        pass_num[0] += 1
        end = min(start + block_size - 1, n - 1)
        insertion_sort_helper(start, end)

    # Merge blocks
    size = block_size
    while size < n:
        for start in range(0, n, size * 2):
            pass_num[0] += 1
            mid = start + size - 1
            end = min(start + size * 2 - 1, n - 1)

            if mid < end:
                merge(start, mid, end)

        size *= 2

    return a, trace
