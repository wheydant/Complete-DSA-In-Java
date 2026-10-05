class Item:
    def __init__(self, val, wt) -> None:
        self.val = val
        self.wt = wt
        self.ratio = val/wt

def fractionalKnapsack(val, wt, capacity):
    n = len(val)
    item_list = []
    for i in range(n):
        item_list.append(Item(val[i], wt[i]))
    
    item_list.sort(key=lambda x: x.ratio, reverse=True)
    
    max_val = 0
    cur_cap = capacity
    
    for item in item_list:
        if item.wt <= cur_cap:
            max_val += item.val
        else:
            max_val += (cur_cap/item.wt)*item.val
        cur_cap -= item.wt
        if cur_cap <= 0: break

    return max_val

print(fractionalKnapsack([60, 100, 120], [10, 20, 30], 50))