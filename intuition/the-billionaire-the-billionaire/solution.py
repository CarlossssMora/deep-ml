def typical_person(salaries):
    n = len(salaries)
    salaries.sort()
    if n % 2 == 0:
        return (salaries[n // 2 - 1] + salaries[n // 2]) / 2
    else:
        return salaries[n // 2]