
def division(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Division par zéro interdite")
    return a / b

def puissance(a: float, n: int) -> float:
    if n < 0:
        raise ValueError("L'exposant ne peut pas être négatif")
    return a ** n

def moyenne(notes: list[float]) -> float:
    if not notes:
        raise ValueError("La liste de notes ne peut pas être vide")
    return sum(notes) / len(notes)