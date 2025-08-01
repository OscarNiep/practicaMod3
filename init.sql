-- Este script se ejecutará automáticamente al crear el contenedor

-- Crear la base de datos si no existe (redundante pero seguro)
SELECT 'CREATE DATABASE sistema_personal'
WHERE NOT EXISTS (SELECT FROM pg_database WHERE datname = 'sistema_personal')\gexec

-- Conectarse a la base de datos
\c sistema_personal

-- Crear tablas si no existen
CREATE TABLE IF NOT EXISTS puestos (
    id_puesto SERIAL PRIMARY KEY,
    nombre_puesto VARCHAR(100) NOT NULL,
    descripcion TEXT,
    nivel VARCHAR(50),
    salario_base DECIMAL(10,2)
);

CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(255) UNIQUE,
    telefono VARCHAR(15),
    fecha_nacimiento DATE,
    id_puesto INT REFERENCES puestos(id_puesto)
);

CREATE TABLE IF NOT EXISTS autenticacion (
    id_credencial SERIAL PRIMARY KEY,
    id_usuario INT NOT NULL REFERENCES usuarios(id_usuario),
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);