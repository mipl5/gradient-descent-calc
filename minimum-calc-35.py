import numpy as np

def f(w,b):
    return w**2 + 6*w + w*b + b**2 + 12

def df_dw(w,b):
    return 2*w + 6 + b

def df_db(w,b):
    return w + 2*b

def GD(w_start, b_start, epoch_num, epsilon, alpha):
    w = w_start
    b = b_start

    for epoch in range(epoch_num):
        if np.abs(df_dw(w,b)) + np.abs(df_db(w,b)) < epsilon:
            print(epoch)
            break

        w = w - alpha * df_dw(w,b)
        b = b - alpha * df_db(w,b)

    print(f"({w},{b})")

GD(w_start=1, b_start=2, epoch_num=1000, epsilon=1e-8, alpha=0.1)