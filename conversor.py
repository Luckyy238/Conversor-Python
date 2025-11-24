def celsius_para_fahrenheit(c):
    return (c * 9/5) + 32


def fahrenheit_para_celsius(f):
    return (f - 32) * 5/9


# Código de teste
if __name__ == "__main__":
    print("Testes:")
    print("0°C =", celsius_para_fahrenheit(0), "°F")
    print("32°F =", fahrenheit_para_celsius(32), "°C")
