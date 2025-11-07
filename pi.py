def pi():
    n=3
    k=4
    while 1:
     y = k -4/n
     n += 2
     k = y +4/n
     n += 2
     print(k)
    return k
print(pi())
#pi/4 = 1 -1/3 + 1/5 - 1/7 + 1/9 ... formülü
