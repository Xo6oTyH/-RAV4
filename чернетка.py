def calculate(km, liters) -> float:
    """
    Обчислює витрату пального на 100 км.
    
    Параметри:
        km (float або int): Пробіг у кілометрах.
        liters (float або int): Витрачене пальне в літрах.
    
    Повертає:
        float: Витрата пального на 100 км.
    
    Викидає ValueError при некоректних даних.
    """
    try:
        km = float(km)
        liters = float(liters)
    except (TypeError, ValueError):
        raise ValueError("Пробіг та пальне повинні бути числами")
    
    if km <= 0:
        raise ValueError("Пробіг має бути більше нуля")
    if liters < 0:
        raise ValueError("Витрачене пальне не може бути від'ємним")

    consumption = liters / km * 100
    return consumption





    
