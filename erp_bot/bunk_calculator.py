from .config import MIN_ATTENDANCE

def calculate_bunk(subjects):
    result = []
    for subj in subjects:
        attended = subj["attended"]
        total = subj["total"]
        code = subj["code"]
        percent = subj["percent"]
        
        can_bunk = 0
        # Simulate additional bunks
        while True:
            new_total = total + can_bunk + 1
            new_percent = (attended / new_total) * 100
            if new_percent < MIN_ATTENDANCE:
                break
            can_bunk += 1
        
        result.append({
            "code": code,
            "percent": percent,
            "can_bunk": can_bunk
        })
    return result
