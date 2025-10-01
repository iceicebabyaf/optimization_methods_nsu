import math
from tabulate import tabulate

def my_func(x):
    return math.e**x + x**2

def sequential_improvement(a, b, eps):
    """
    ===============================================================================
    function for finding minimum value for any fucntion in some range
    ===============================================================================
    input:
        - a  ------- left bound of the range
        - b  ------- right bound of the range
        - eps ------ required accuracy
    ===============================================================================
    output:
        - x_ans -------------- point in the range where function has minimum value
        - f_ans -------------- f(x_ans)
        - cnt = 2 * n + 3 ---- number of compiling f(x)
        - while_cnt ---------- number of iterations
    ===============================================================================
    """
    cnt = 0
    delta = (b - a) / 4   # начальный шаг

    # initial 5 dots
    x_vals = [a + i*delta for i in range(5)]
    f_vals = [my_func(x) for x in x_vals]; cnt += 5
    compiled = dict(zip(x_vals, f_vals))
    while_cnt = 1 # taking this action as 1 range


    while (b - a) > 2*eps:
        while_cnt += 1
        # finding minimum
        min_idx = f_vals.index(min(f_vals))
        x_min, f_min = x_vals[min_idx], f_vals[min_idx]
        
        # making range shorter
        if min_idx == 0:  
            a, b = x_vals[0], x_vals[1]
        elif min_idx == len(x_vals)-1:
            a, b = x_vals[-2], x_vals[-1]
        else:
            a, b = x_vals[min_idx-1], x_vals[min_idx+1]
        
        # decreasing step
        delta = (b - a) / 4

        # new 5 dots (we have already compiled few of them (2-3) )
        x_vals = [a + i*delta for i in range(5)]
        f_vals = []
        for x in x_vals:
            if x not in compiled:
                fx = my_func(x)
                compiled[x] = fx
                cnt += 1
            else:
                fx = compiled[x]
            f_vals.append(fx)
    
    # answer
    x_ans = (a + b) / 2
    if x_ans not in compiled:
        f_ans = my_func(x_ans); cnt += 1
    else:
        f_ans = compiled[x_ans]
    
    return x_ans, f_ans, cnt, while_cnt



x_ans_4, f_ans_4, cnt_4, while_cnt_4 = sequential_improvement(-1, 1, 1e-4)
x_ans_3, f_ans_3, cnt_3, while_cnt_3 = sequential_improvement(-1, 1, 1e-3)


table = [
    ["Точка", x_ans_4, x_ans_3],
    ["Значение в точке", f_ans_4, f_ans_3],
    ["Количество вычислений функции (2n + 3)", cnt_4, cnt_3],
    ["Количество итераций (n)", while_cnt_4, while_cnt_3]
]

# Вывод таблицы с тремя столбцами
print(tabulate(table, headers=["Показатель", "Значение (eps = 1e-4)", "Значение (eps = 1e-3)"], tablefmt="fancy_grid", floatfmt=".10f"))