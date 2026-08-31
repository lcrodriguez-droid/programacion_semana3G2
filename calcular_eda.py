from datetime import date
from colorama import Fore
try:
    año_nac = int(input("Ingrese su año de nacimiento: "))
    edad = date.today().year - año_nac
    if edad >= 18:
        print("Usted es mayor de edad.")
    else:
        print("Usted es menor de edad.")
except ValueError:
    print(f"{Fore.RED}Por favor, ingrese un año de nacimiento válido.{Fore.RESET_ALL}")