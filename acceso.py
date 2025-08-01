import psycopg2
import getpass
import sys
import io
import re
from datetime import datetime
import traceback

# Configuración robusta de UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "sistema_personal"
DB_USER = 'Admin'
DB_PASSWORD = "dbpassword123"  # Asegúrate que coincide con docker-compose

def conectar_db():
    try:
        # Conexión con manejo explícito de codificación
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            client_encoding='utf8',
            options="-c client_encoding=UTF-8"  # Opcional, para asegurar compatibilidad
        )
        
        # Establecer codificación explícitamente
        conn.set_client_encoding('UTF8')
        return conn
        
    except Exception as e:
        # Manejo seguro del error
        error_msg = str(e)
        try:
            # Intentar decodificar como UTF-8 primero
            decoded = error_msg.encode('latin1').decode('utf-8', errors='replace')
        except:
            # Si falla, usar reemplazos
            decoded = error_msg.encode('utf-8', errors='replace').decode('utf-8', errors='replace')
        
        print(f"Error de conexión: {decoded}")
        return None

def validar_email(email):
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, email) is not None

def validar_fecha(fecha_str):
    try:
        datetime.strptime(fecha_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

def usuario_existe(conn, username):
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM autenticacion WHERE username = %s", (username,))
        return cursor.fetchone() is not None
    except Exception as e:
        print(f"Error al verificar usuario: {e}")
        return True

def registrar_usuario():
    conn = conectar_db()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        
        print("\n" + "="*40)
        print("REGISTRO DE NUEVO USUARIO")
        print("="*40)
        
        nombre = input("Nombre completo: ")
        
        while True:
            correo = input("Correo electrónico: ")
            if validar_email(correo):
                break
            print("❌ Formato de correo inválido. Intente nuevamente.")
        
        telefono = input("Teléfono: ")
        
        while True:
            fecha_nacimiento = input("Fecha de nacimiento (YYYY-MM-DD): ")
            if validar_fecha(fecha_nacimiento):
                break
            print("❌ Formato de fecha inválido. Use YYYY-MM-DD.")
        
        cursor.execute("SELECT id_puesto, nombre_puesto FROM puestos")
        puestos = cursor.fetchall()
        
        print("\nPuestos disponibles:")
        for id_puesto, nombre in puestos:
            print(f"{id_puesto}. {nombre}")
        
        while True:
            try:
                id_puesto = int(input("\nSeleccione ID del puesto: "))
                if any(id_puesto == puesto[0] for puesto in puestos):
                    break
                print("❌ ID de puesto inválido.")
            except ValueError:
                print("❌ Ingrese un número válido.")
        
        while True:
            username = input("\nNombre de usuario: ")
            if not usuario_existe(conn, username):
                break
            print("❌ Este nombre de usuario ya está en uso. Elija otro.")
        
        while True:
            password = getpass.getpass("Contraseña (mínimo 8 caracteres): ")
            if len(password) >= 8:
                break
            print("❌ La contraseña debe tener al menos 8 caracteres.")
        
        confirm_password = getpass.getpass("Confirme la contraseña: ")
        
        if password != confirm_password:
            print("❌ Las contraseñas no coinciden. Registro cancelado.")
            return
        
        cursor.execute(
            """INSERT INTO usuarios (nombre, correo, telefono, fecha_nacimiento, id_puesto) 
            VALUES (%s, %s, %s, %s, %s) RETURNING id_usuario""",
            (nombre, correo, telefono, fecha_nacimiento, id_puesto)
        )
        
        id_usuario = cursor.fetchone()[0]
        
        cursor.execute(
            "INSERT INTO autenticacion (id_usuario, username, password_hash) VALUES (%s, %s, %s)",
            (id_usuario, username, password)
        )
        
        conn.commit()
        print("\n✅ ¡Usuario registrado exitosamente!")
        print(f"ID de usuario: {id_usuario}")
        
    except Exception as e:
        conn.rollback()
        # Manejo detallado del error
        error_msg = str(e)
        try:
            decoded = error_msg.encode('latin1').decode('utf-8', errors='replace')
        except:
            decoded = error_msg.encode('utf-8', errors='replace').decode('utf-8', errors='replace')
        print(f"❌ Error durante el registro: {decoded}")
        traceback.print_exc()
    finally:
        if conn:
            cursor.close()
            conn.close()

def obtener_datos_usuario(username, password):
    conn = conectar_db()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        query = """
        SELECT u.id_usuario, u.nombre, u.correo, u.telefono, 
               u.fecha_nacimiento, p.nombre_puesto, p.salario_base
        FROM autenticacion a
        JOIN usuarios u ON a.id_usuario = u.id_usuario
        JOIN puestos p ON u.id_puesto = p.id_puesto
        WHERE a.username = %s AND a.password_hash = %s;
        """
        cursor.execute(query, (username, password))
        usuario = cursor.fetchone()

        if usuario:
            print("\n=== Datos del empleado ===")
            print(f"ID: {usuario[0]}")
            print(f"Nombre: {usuario[1]}")
            print(f"Correo: {usuario[2]}")
            print(f"Teléfono: {usuario[3]}")
            print(f"Fecha Nacimiento: {usuario[4]}")
            print(f"Puesto: {usuario[5]}")
            print(f"Salario Base: ${usuario[6]:,.2f}")
        else:
            print("\nCredenciales incorrectas")
        
        cursor.close()
        conn.close()
    except Exception as e:
        # Manejo detallado del error
        error_msg = str(e)
        try:
            decoded = error_msg.encode('latin1').decode('utf-8', errors='replace')
        except:
            decoded = error_msg.encode('utf-8', errors='replace').decode('utf-8', errors='replace')
        print(f"Error en consulta: {decoded}")
        traceback.print_exc()
def listar_usuarios():
    conn = conectar_db()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        query = """
        SELECT u.id_usuario, u.nombre, u.correo, u.telefono, u.fecha_nacimiento, 
               p.nombre_puesto, a.username
        FROM usuarios u
        JOIN puestos p ON u.id_puesto = p.id_puesto
        JOIN autenticacion a ON u.id_usuario = a.id_usuario
        ORDER BY u.id_usuario;
        """
        cursor.execute(query)
        usuarios = cursor.fetchall()

        print("\n=== Lista de Usuarios ===")
        for u in usuarios:
            print(f"\nID: {u[0]}")
            print(f"Nombre: {u[1]}")
            print(f"Correo: {u[2]}")
            print(f"Teléfono: {u[3]}")
            print(f"Fecha de Nacimiento: {u[4]}")
            print(f"Puesto: {u[5]}")
            print(f"Usuario: {u[6]}")
    except Exception as e:
        print(f"❌ Error al listar usuarios: {e}")
        traceback.print_exc()
    finally:
        cursor.close()
        conn.close()


def eliminar_usuario():
    conn = conectar_db()
    if not conn:
        return
    
    try:
        cursor = conn.cursor()
        username = input("Ingrese el nombre de usuario a eliminar: ")

        cursor.execute("SELECT id_usuario FROM autenticacion WHERE username = %s", (username,))
        result = cursor.fetchone()

        if result:
            id_usuario = result[0]

            confirm = input(f"¿Seguro que desea eliminar al usuario '{username}'? (s/n): ").lower()
            if confirm == 's':
                cursor.execute("DELETE FROM autenticacion WHERE id_usuario = %s", (id_usuario,))
                cursor.execute("DELETE FROM usuarios WHERE id_usuario = %s", (id_usuario,))
                conn.commit()
                print("✅ Usuario eliminado exitosamente.")
            else:
                print("❌ Operación cancelada.")
        else:
            print("❌ Usuario no encontrado.")
    except Exception as e:
        conn.rollback()
        print(f"❌ Error al eliminar usuario: {e}")
        traceback.print_exc()
    finally:
        cursor.close()
        conn.close()


def modificar_usuario():
    conn = conectar_db()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        username = input("Ingrese el nombre de usuario a modificar: ")
        cursor.execute("""
            SELECT u.id_usuario, u.nombre, u.correo, u.telefono, u.fecha_nacimiento, u.id_puesto
            FROM usuarios u
            JOIN autenticacion a ON u.id_usuario = a.id_usuario
            WHERE a.username = %s
        """, (username,))
        usuario = cursor.fetchone()

        if usuario:
            id_usuario = usuario[0]
            print(f"\nEditando al usuario '{username}' (dejar vacío para mantener valor actual)\n")
            nuevo_nombre = input(f"Nombre actual ({usuario[1]}): ") or usuario[1]
            nuevo_correo = input(f"Correo actual ({usuario[2]}): ") or usuario[2]
            nuevo_telefono = input(f"Teléfono actual ({usuario[3]}): ") or usuario[3]
            nueva_fecha = input(f"Fecha nacimiento actual ({usuario[4]}): ") or usuario[4]

            cursor.execute("SELECT id_puesto, nombre_puesto FROM puestos")
            puestos = cursor.fetchall()
            print("\nPuestos disponibles:")
            for p in puestos:
                print(f"{p[0]}. {p[1]}")
            nuevo_id_puesto = input(f"ID puesto actual ({usuario[5]}): ") or usuario[5]

            cursor.execute("""
                UPDATE usuarios 
                SET nombre=%s, correo=%s, telefono=%s, fecha_nacimiento=%s, id_puesto=%s
                WHERE id_usuario=%s
            """, (nuevo_nombre, nuevo_correo, nuevo_telefono, nueva_fecha, nuevo_id_puesto, id_usuario))
            conn.commit()
            print("✅ Usuario actualizado correctamente.")
        else:
            print("❌ Usuario no encontrado.")
    except Exception as e:
        conn.rollback()
        print(f"❌ Error al modificar usuario: {e}")
        traceback.print_exc()
    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    print("=== Sistema de Gestión de Personal ===")
    
    while True:
        print("\nMenú Principal:")
        print("1. Iniciar sesión")
        print("2. Registrar nuevo usuario")
        print("3. Ver todos los usuarios")
        print("4. Eliminar usuario")
        print("5. Modificar usuario")
        print("6. Salir")
        
        try:
            opcion = input("\nSeleccione una opción: ")
            
            if opcion == "1":
                username = input("Usuario: ")
                password = getpass.getpass("Contraseña: ")
                obtener_datos_usuario(username, password)
            elif opcion == "2":
                registrar_usuario()
            elif opcion == "3":
                listar_usuarios()
            elif opcion == "4":
                eliminar_usuario()
            elif opcion == "5":
                modificar_usuario()
            elif opcion == "6":
                print("¡Hasta pronto!")
                break
            else:
                print("❌ Opción no válida. Intente nuevamente.")
                
        except Exception as e:
            error_msg = str(e)
            try:
                decoded = error_msg.encode('latin1').decode('utf-8', errors='replace')
            except:
                decoded = error_msg.encode('utf-8', errors='replace').decode('utf-8', errors='replace')
            print(f"❌ Error inesperado: {decoded}")
