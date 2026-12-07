# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA - Problema 4: Videoteca Digital
# ==============================================================================

# ------------------------------------------------------------------------------
# BLOQUE 1: CREACIÓN DE LA MATRIZ DE DATOS
# ------------------------------------------------------------------------------
# 'def' sirve para definir una función (un bloque de código reutilizable).
# Los paréntesis vacíos () indican que no necesita recibir datos externos.
def crear_catalogo():
    # Creamos la variable 'catalogo' que almacena una MATRIZ (lista de listas).
    # Cumple el requisito de tener al menos 7 títulos (aquí incluimos 8 filas).
    # Cada fila tiene 4 columnas: [Título (0), Año (1), Calificación (2), Género (3)]
    catalogo = [
        ["Duna: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["Oppenheimer", 2023, 8.5, "Drama Histórico"],
        ["El Padrino", 1972, 9.2, "Crimen"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Intensa-Mente 2", 2024, 7.8, "Animación"],
        ["El Caballero de la Noche", 2008, 9.0, "Acción"],
        ["Parásitos", 2019, 8.5, "Suspenso"]
    ]
    # 'return' devuelve la matriz completa hacia donde sea llamada esta función.
    return catalogo


# ------------------------------------------------------------------------------
# BLOQUE 2: FUNCIÓN PARA VISUALIZAR EL CATÁLOGO EN TABLA
# ------------------------------------------------------------------------------
# Recibe como parámetro entre paréntesis la matriz 'catalogo'.
def mostrar_catalogo(catalogo):
    # 'print' muestra mensajes en consola. '\n' agrega un salto de línea arriba.
    print("\n--- CATÁLOGO ACTUAL DE LA VIDEOTECA ---")
    # La 'f' antes de las comillas (f-string) permite dar formato de columnas.
    # ':<38' reserva 38 espacios alineados a la izquierda para que quede recto.
    print(f"{'TÍTULO':<38} | {'AÑO':<6} | {'CALIF.':<6} | {'GÉNERO'}")
    # Multiplica el guion '-' por 75 para dibujar una línea separadora.
    print("-" * 75)
    
    # 'for' es una estructura repetitiva (ciclo) que recorre la matriz fila por fila.
    # En cada vuelta, 'fila' toma los datos de una película distinta.
    for fila in catalogo:
        # Accedemos a cada columna mediante su índice (empezando desde 0):
        # fila[0] = Título | fila[1] = Año | fila[2] = Calificación | fila[3] = Género
        print(f"{fila[0]:<38} | {fila[1]:<6} | {fila[2]:<6} | {fila[3]}")
    print("-" * 75)


# ------------------------------------------------------------------------------
# BLOQUE 3: MÓDULO PRINCIPAL DE CONTEO (LÓGICA DE NEGOCIO DEL PROBLEMA 4)
# ------------------------------------------------------------------------------
# Esta función cumple el requisito central: recibe la matriz, la calificación mínima
# ('calificacion_umbral') y el año mínimo ('anio_limite').
def contar_titulos_criterios(catalogo, calificacion_umbral, anio_limite):
    # Inicializamos una variable acumuladora en 0 para contar los títulos que cumplan.
    contador = 0
    
    # Recorremos cada película (fila) dentro de la matriz 'catalogo'.
    for fila in catalogo:
        # Extraemos las columnas que pide evaluar el problema:
        anio_lanzamiento = fila[1]  # Columna 1: Año de lanzamiento
        calificacion = fila[2]      # Columna 2: Calificación (1 a 10)
        
        # 'if' evalúa la condición. '>=' significa "mayor o igual que".
        # El operador lógico 'and' exige que AMBAS condiciones se cumplan al mismo tiempo.
        if calificacion >= calificacion_umbral and anio_lanzamiento >= anio_limite:
            # 'contador += 1' suma 1 al contador (equivale a: contador = contador + 1).
            contador += 1
            
    # Al terminar de revisar toda la matriz, retornamos el número total contado.
    return contador


# ------------------------------------------------------------------------------
# BLOQUE 4: FUNCIÓN PRINCIPAL (MENÚ INTERACTIVO Y CONTROL DEL PROGRAMA)
# ------------------------------------------------------------------------------
def main():
    # Llamamos a la función crear_catalogo() y guardamos la matriz en 'matriz_videoteca'.
    matriz_videoteca = crear_catalogo()
    # Creamos la variable 'opcion' vacía para controlar el menú.
    opcion = ""

    # 'while' es un ciclo que repite el menú mientras 'opcion' sea diferente (!=) de "4".
    while opcion != "4":
        print("\n=======================================================")
        print("   SISTEMA DE GESTIÓN DE VIDEOTECA DIGITAL - MENÚ      ")
        print("=======================================================")
        print("1. Ver catálogo completo de títulos")
        print("2. Consultar con criterios por defecto (Calif >= 8.5 y Año >= 2020)")
        print("3. Consultar ingresando mis propios criterios")
        print("4. Salir del programa")
        print("=======================================================")
        
        # 'input' pausa el programa y captura como texto el número que digite el usuario.
        opcion = input("Seleccione una opción (1 - 4): ")

        # 'if / elif / else' evalúan qué número eligió el usuario ('==' compara igualdad).
        if opcion == "1":
            # Llama a la función que imprime la tabla completa.
            mostrar_catalogo(matriz_videoteca)

        elif opcion == "2":
            # Definimos valores fijos de prueba para mostrar una consulta rápida.
            umbral = 8.5
            anio = 2020
            # Llamamos a la función de conteo y guardamos su respuesta en 'total'.
            total = contar_titulos_criterios(matriz_videoteca, umbral, anio)
            print(f"\n[RESULTADO] Criterios: Calificación >= {umbral} y Año >= {anio}")
            print(f"--> Total de títulos que cumplen ambos criterios: {total}")

        elif opcion == "3":
            # 'try' intenta ejecutar el código; si el usuario escribe letras en vez de
            # números, 'except ValueError' atrapa el error sin que el programa se cierre.
            try:
                # 'float()' convierte el texto ingresado en número decimal.
                umbral = float(input("\nIngrese la calificación mínima (1.0 a 10.0): "))
                # 'int()' convierte el texto ingresado en número entero.
                anio = int(input("Ingrese el año de lanzamiento mínimo (ej. 2015): "))
                
                # Validamos que la nota esté entre 1 y 10 y el año sea lógico (> 1900).
                if 1.0 <= umbral <= 10.0 and anio > 1900:
                    total = contar_titulos_criterios(matriz_videoteca, umbral, anio)
                    print(f"\n[RESULTADO] Criterios: Calificación >= {umbral} y Año >= {anio}")
                    print(f"--> Total de títulos que cumplen ambos criterios: {total}")
                else:
                    print("\n[Error] La calificación debe ser de 1 a 10 y el año mayor a 1900.")
            except ValueError:
                print("\n[Error] Debe ingresar valores numéricos válidos.")

        elif opcion == "4":
            # Mensaje de despedida antes de que el ciclo 'while' termine.
            print("\nSaliendo del sistema. ¡Hasta pronto!")

        else:
            # Se ejecuta si el usuario digita cualquier tecla distinta a 1, 2, 3 o 4.
            print("\n[Error] Opción no válida. Por favor digite un número del 1 al 4.")


# ------------------------------------------------------------------------------
# BLOQUE 5: PUNTO DE ENTRADA DEL PROGRAMA
# ------------------------------------------------------------------------------
# Esta estructura estándar en Python verifica que el archivo se está ejecutando
# directamente como programa principal y arranca llamando a la función main().
if __name__ == "__main__":
    main()