def f1(w):
    return 4*w - 2

def f2(w):
    return 2*w + 5

def g1(w):
    return f1(w) ** 4

def g2(w):
    return f2(w) ** 5

def j(w):
    return g1(w) + g2(w)

def df1dw():
    return 4

def df2dw():
    return 2

def dg1df1(f1_val):
    return 4 * f1_val ** 3

def dg2df2(f2_val):
    return 5 * f2_val ** 4

def djdg1(g1_val, g2_val=0):
    return 1 + g1_val * g2_val


def djdg2(g1_val, g2_val=0):
    # mf: dj/dg2 = d(g1)/dg2 + d(g2)/dg2 = 0 + 1
    return g2_val * g1_val + 1


def djdw(w):
    part1 = djdg1(g1(w), g2(w)) * dg1df1(f1(w)) * df1dw()
    part2 = djdg2(g2(w), g1(w)) * dg2df2(f2(w)) * df2dw()
    return part1 + part2