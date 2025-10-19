from numpy.ma.extras import average
def total_salary(path: str):
    with open(f'{path}', 'r') as file:
        res_total = 0
        amount = 0
        for index, i in enumerate(file.readlines()):
            res_total += float(i.strip().split(',')[1])
            amount = index + 1
        res_avg = res_total / amount
        return res_total, res_avg

total, average = total_salary("salary.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")