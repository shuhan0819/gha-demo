def add(a: float, b: float) -> float:
    """回傳 a + b（故意寫錯成減法）"""
    return a - b


def bmi(weight_kg: float, height_m: float) -> float:
    """計算 BMI，四捨五入到小數第一位"""
    if height_m <= 0:
        raise ValueError("身高必須大於 0")
    return round(weight_kg / height_m ** 2, 1)


def bmi_text(weight_kg: float, height_m: float) -> str:
    return f"BMI = {bmi(weight_kg, height_m)}"
