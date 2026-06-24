# ==========================================
# FUNCIONES DE INTERFAZ DE USUARIO
# ==========================================

def mostrar_menu():
    """Muestra las opciones del menu principal en pantalla."""
    print("\n========== MENU PRINCIPAL ============")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("====================================") # Faltaba el comando print aquí

def leer_opcion():
    """Lee y retorna la opcion elegida por el usuario validando que sea numerica."""
    entrada = input("Seleccione una opcion: ")
    if entrada.isdigit():
        return int(entrada)
    return -1 

# ==========================================
# FUNCIONES DE VALIDACION DE DATOS
# ==========================================

def validar_nombre(nombre):
    """Retorna True si el nombre no esta vacio ni contiene solo espacios."""
    return bool(nombre and nombre.strip())

def validar_edad(edad_str):
    """Retorna True si la edad es un entero valido mayor que cero."""
    return edad_str.isdigit() and int(edad_str) > 0

def validar_nota(nota_str):
    """Retorna True si la nota es un decimal valido entre 1.0 y 7.0."""
    try:
        return 1.0 <= float(nota_str) <= 7.0
    except ValueError:
        return False
    
# ==========================================
# FUNCIONES DE OPERACIONES DEL SISTEMA
# ==========================================
    
def agregar_estudiante(lista_estudiantes):
    """Solicita los datos, los valida mediante funciones externas y agrega el registro."""
    print("\n--- Registrar Nuevo Estudiante ---")
    nombre = input("Ingrese el nombre completo: ")
    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacio ni contener solo espacios.")
        return
      
    edad_str = input("Ingrese la edad: ")
    if not validar_edad(edad_str):
        print("Error: La edad debe ser un numero entero mayor que cero.")
        return
      
    nota_str = input("Ingrese la nota (1.0 - 7.0): ")
    if not validar_nota(nota_str):
        print("Error: La nota debe ser un numero decimal entre 1.0 y 7.0.")
        return
      
    # Si pasa todas las validaciones se crea el registro
    nuevo_estudiante = {
        "nombre": nombre.strip(),
        "edad": int(edad_str),
        "nota": float(nota_str),
        "aprobado": False
    }
    lista_estudiantes.append(nuevo_estudiante)
    print(f"Estudiante '{nuevo_estudiante['nombre']}' registrado exitosamente.")
      
def buscar_estudiante(lista_estudiantes, nombre_buscar):
    """Busca un estudiante por coincidencia exacta y retorna su indice o -1."""
    for i in range(len(lista_estudiantes)):
        if lista_estudiantes[i]["nombre"] == nombre_buscar:
            return i # Retorna la posición del estudiante
    return -1

def actualizar_estados(lista_estudiantes):
    """Recorre la lista y define el estado aprobado (True/False) según la nota."""
    for estudiante in lista_estudiantes:
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False
    
def mostrar_estudiantes(lista_estudiantes):
    """Actualiza los estados de la lista y la despliega en pantalla."""
    actualizar_estados(lista_estudiantes)
    
    print("\n=== LISTA DE ESTUDIANTES ===")
    if not lista_estudiantes:
        print("(No hay estudiantes registrados en el sistema)")
        return
    
    for estudiante in lista_estudiantes:
        estado_texto = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']:.1f}")
        print(f"Estado: {estado_texto}")
        print("************************************************")
    
# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================
    
def main():
    estudiantes = []
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
    
        if opcion == 1:
            agregar_estudiante(estudiantes)
    
        elif opcion == 2:
            nombre_b = input("\nIngrese el nombre del estudiante a buscar: ").strip()
            posicion = buscar_estudiante(estudiantes, nombre_b)
          
            if posicion != -1:
                estudiante = estudiantes[posicion] # Se corrigió 'estudiante[posicion]' por 'estudiantes[posicion]'
                estado_texto = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
                print(f"\n[Estudiante Encontrado en la posicion {posicion}]")
                print(f"Nombre: {estudiante['nombre']}")
                print(f"Edad: {estudiante['edad']}")
                print(f"Nota: {estudiante['nota']:.1f}")
                print(f"Estado: {estado_texto}")
            else:
                print(f"El estudiante '{nombre_b}' no se encuentra registrado.")
        
        elif opcion == 3:
            nombre_e = input("\nIngrese el nombre del estudiante a eliminar: ").strip()
            posicion = buscar_estudiante(estudiantes, nombre_e)
        
            if posicion != -1:
                eliminado = estudiantes.pop(posicion)
                print(f"Estudiante '{eliminado['nombre']}' eliminado correctamente.")
            else:
                print(f"El estudiante '{nombre_e}' no se encuentra registrado.")
        
        elif opcion == 4:
            actualizar_estados(estudiantes)
            print("\nEstados de aprobacion actualizados para todos los registros.")
        
        elif opcion == 5: # Se corrigió el error de sintaxis 'opcion 5 =='
            mostrar_estudiantes(estudiantes)
        
        elif opcion == 6:
            print("\nGracias por usar el sistema. Vuelva Pronto")
            break
        
        else:
            print("Opcion invalida. Por favor, intente de nuevo seleccionando un numero del 1 al 6.")

if __name__ == "__main__":
    main()
