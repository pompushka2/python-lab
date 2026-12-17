def find_common_elements(list1, list2):
    res = []
    for x in list1:
        if x in res:
            continue
        for y in list2:
            if x == y:
                res.append(x)
                break
    return res