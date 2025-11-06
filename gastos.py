"""Aplicación consola para registrar y resumir gastos.

Permite agregar gastos con una categoría y un monto, listar los gastos
registrados y mostrar un resumen por categoría. Los gastos se mantienen
en memoria en una lista de diccionarios con las claves ``categoria``
y ``monto``.
"""


def main():
     """Ejecuta el menú principal del sistema de control de gastos.

     Presenta opciones para agregar un gasto, ver todos los gastos,
     ver el resumen por categoría o salir. Interactúa con el usuario
     a través de la entrada estándar y no devuelve valor.
     """
     print("Bienvenido al sistema de control de gastos!\n")

     lista_gasto = [
          {"categoria": "Agua", "monto": "3033"},
          {"categoria": "Luz", "monto": "2521"},
          {"categoria": "Auto", "monto": "28332"},
     ]

     while True:
          print(
               """1. Agregar gasto.
2. Ver todos los gastos.
3. Ver resumen por categoría.
4. Salir.
Por favor ingrese una opción:"""
          )
          texto = input("->")
          option = validacion_datos(texto)

          match option:
               case 1:
                    print("")
                    categoria = input("Ingrese categoria: ")
                    if categoria.strip():
                         try:
                              monto = int(input("Ingrese monto: "))
                              print("")
                              lista_gasto.append({"categoria": categoria, "monto": monto})
                              print(
                                   f"Monto del gasto: {monto}\nCategoria: {categoria}\nGasto agregado con exito!\n"
                              )
                         except ValueError:
                              print("Error! El monto debe ser un numero entero.\n")
               case 2:
                    print("Los montos son los siguientes:")
                    print(">>>>>>>>>>>>>>>>>> ")
                    for gasto in lista_gasto:
                         print(f" {gasto['monto']}")
                    print(">>>>>>>>>>>>>>>>>>> ")
               case 3:
                    for gasto in lista_gasto:
                         print(f"{gasto['categoria']} = {gasto['monto']}")
               case 4:
                    print("Gracias por utilizar el sistema")
                    break
               case _:
                    print("Opcion invalida ingrese 1,2,3 o 4")


def validacion_datos(option):
     """Valida la selección del menú proporcionada por el usuario.

     Args:
          option (str): Texto ingresado por el usuario.

     Returns:
          int | None: Devuelve el entero entre 1 y 4 si es válido; de lo
          contrario devuelve ``None``.
     """
     if option.isdigit() and 1 <= int(option) <= 4:
          return int(option)
     return None


if __name__ == "__main__":
     main()