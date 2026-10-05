def shortestJob(bt):
    bt.sort()
    t = 0
    wait = 0
    for time in bt:
        wait += t
        t += time
    return wait/len(bt)

print(shortestJob([4, 3, 7, 1, 2]))

# 1, 2, 3, 4, 7