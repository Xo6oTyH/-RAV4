while  True:
    probig = float(input("Вкажіть пробіг KM: "))
    if probig == 0:
        break
    palne = float(input("Вкажіть витрачене пальне L: "))
    vitrata_na_sto = palne / probig * 100
    if ZeroDivisionError:
        print("На ноль не ділять")  
    print(vitrata_na_sto)
    if vitrata_na_sto < 7:
        print("Економно")
    elif vitrata_na_sto >=7 and vitrata_na_sto <=10:
        print("Нормально")
    else:
        print("Багато")







    
