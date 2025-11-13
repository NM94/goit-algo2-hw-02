from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int    

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    sorted_jobs = sorted(
        print_jobs,
        key=lambda x: (x["priority"])
    )

    max_volume = constraints["max_volume"]
    max_items = constraints["max_items"]

    print_order = []
    total_time = 0
    current_banch = []
    current_volume = 0
    
    for job in sorted_jobs:
        if (current_volume + job["volume"] <= max_volume and
            len(current_banch) < max_items):
            current_banch.append(job)
            current_volume += job["volume"]
        else:
            banch_time = max(j["print_time"] for j in current_banch)
            total_time += banch_time
            print_order.extend([j["id"] for j in current_banch])

            current_banch = [job]
            current_volume = job["volume"]
    
    if current_banch:
        banch_time = max(j["print_time"] for j in current_banch)
        total_time += banch_time
        print_order.extend([j["id"] for j in current_banch])

    return {
        "print_order": print_order,
        "total_time": total_time
    }

def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},  
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},   
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}   
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):") 
    result1 = optimize_printing(test1_jobs, constraints) 
    print(f"Порядок друку: {result1['print_order']}") 
    print(f"Загальний час: {result1['total_time']} хвилин") 

    print("\nТест 2 (різні пріоритети):") 
    result2 = optimize_printing(test2_jobs, constraints) 
    print(f"Порядок друку: {result2['print_order']}") 
    print(f"Загальний час: {result2['total_time']} хвилин") 

    print("\nТест 3 (перевищення обмежень):") 
    result3 = optimize_printing(test3_jobs, constraints) 
    print(f"Порядок друку: {result3['print_order']}") 
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()
