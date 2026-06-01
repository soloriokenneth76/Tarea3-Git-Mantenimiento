def sumar(a: float, b: float) -> float:
    return a + b
def resta(a: float, b: float) -> float:
    return a - b
def multiplicacion(a: float, b: float) -> float:
    return a * b
def divicion(a: float, b: float) -> float:
    return a / b

if __name__ == "__main__":
    print("-- Calculadora V1.0 --")
    num1 = float(input("Primer numero: "))
    num2 = float(input("Segundo numero: "))
    result_suma = sumar(num1, num2)
    result_resta = resta(num1, num2)
    result_multiplicacion = multiplicacion(num1, num2)
    result_divicion = divicion(num1, num2)
    print(f"Suma: {result_suma}")
    print(f"Resta: {result_resta}")
    print(f"Multilplicacion: {result_multiplicacion}")
    print(f"Divicion: {result_divicion}")