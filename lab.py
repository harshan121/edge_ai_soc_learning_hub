import sys
def simulate(delay, latest):
    i = finish = 0
    ages = []
    while i < 100:
        start = max(finish, i*20)
        if latest:
            i = min(99, start//20)
        finish = start + 19 + (delay if i%10 == 9 else 0)
        ages.append(finish-i*20)
        i += 1
    return max(ages), sum(a>20 for a in ages), 100-len(ages)

if __name__ == '__main__':
    assert simulate(3,False)==simulate(3,True)==(22,19,0)
    assert simulate(0,False)==(19,0,0)
    assert simulate(25,True)[2]>0
    for delay in ([int(sys.argv[1])] if len(sys.argv)>1 else [3,25]):
        for latest in [False,True]:
            print(delay,'ms DMA', 'Latest' if latest else 'FIFO',
                  ' (max age in ms, late, dropped)',simulate(delay,latest))
