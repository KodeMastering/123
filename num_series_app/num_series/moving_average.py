from __future__ import annotations
from typing import List, Sequence
import time 
from collections import deque 
from typing import List, Sequence 

def check_window(window: int, n: int) -> None:
    if isinstance(window, bool) or not isinstance(window, int) or window < 1:
        raise ValueError(f"window должно быть целым числом >= 1 (получено: {window!r})")
    if window > n:
        raise ValueError(
            f"window ({window}) не может превышать длину ряда ({n})"
        )


def simple_moving_average(data: Sequence[float], window: int) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст: расчёт скользящей средней невозможен")
    
    n = len(data)
    check_window(window, n)

    running = float(sum(data[:window]))
    result = [running / window]

    for i in range(window, n):
        running += data[i] - data[i - window]
        result.append(running / window)

    return result

def simple_moving_average_deque(data: Sequence[float], window: int) -> List[float]: 
    """SMA с использованием deque (двусторонней очереди).""" 
    check_window(window, len(data)) 
    result = [] 
    d = deque() 
    running_sum = 0.0 
    for x in data: 
        d.append(x) 
        running_sum += x 
        if len(d) > window: 
            running_sum -= d.popleft() 
        if len(d) == window: 
            result.append(running_sum / window) 
    return result



def centered_moving_average(data: Sequence[float], window: int) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст: расчёт центрированной MA невозможен")
    
    n = len(data)
    check_window(window, n)

    if window % 2 == 0:
        raise ValueError(
            f"Для центрированной MA окно должно быть нечётным (получено: {window})"
        )

    return simple_moving_average(data, window)


def exponential_moving_average(data: Sequence[float], alpha: float) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст: расчёт EMA невозможен")

    if isinstance(alpha, bool) or not isinstance(alpha, (int, float)) or not (0 < alpha <= 1):
        raise ValueError(
            f"Коэффициент alpha должен быть в диапазоне (0, 1] (получено: {alpha!r})"
        )

    result: List[float] = [float(data[0])]
    for i in range(1, len(data)):
        ema_val = alpha * data[i] + (1.0 - alpha) * result[i - 1]
        result.append(ema_val)

    return result

def benchmark_moving_average(data: Sequence[float], window: int, repeats: int = 1000) -> dict: 
    """ 
    Замеряет среднее время выполнения SMA для реализаций на list и deque. 
    Возвращает словарь с ключами 'list' и 'deque' (время в секундах). 
    """ 
    # Проверка корректности окна (выбросит ValueError при необходимости) 
    check_window(window, len(data)) 
    # Замер для list-реализации (существующая simple_moving_average) 
    t0 = time.perf_counter() 
    for _ in range(repeats): 
        simple_moving_average(data, window) 
    t_list = (time.perf_counter() - t0) / repeats 
    # Замер для deque-реализации 
    t0 = time.perf_counter() 
    for _ in range(repeats): 
        simple_moving_average_deque(data, window) 
    t_deque = (time.perf_counter() - t0) / repeats 
    return {"list": t_list, "deque": t_deque} 