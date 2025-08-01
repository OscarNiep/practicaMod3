-- Insertar puestos si no existen
INSERT INTO puestos (id_puesto, nombre_puesto, descripcion, nivel, salario_base)
VALUES (1, 'Gerente', 'Responsable del departamento', 'Alto', 25000.00)
ON CONFLICT (id_puesto) DO NOTHING;

INSERT INTO puestos (id_puesto, nombre_puesto, descripcion, nivel, salario_base)
VALUES (2, 'Desarrollador Senior', 'Desarrollo de aplicaciones', 'Medio-Alto', 18000.00)
ON CONFLICT (id_puesto) DO NOTHING;

INSERT INTO puestos (id_puesto, nombre_puesto, descripcion, nivel, salario_base)
VALUES (3, 'Analista', 'Analizar requerimientos', 'Medio', 15000.00)
ON CONFLICT (id_puesto) DO NOTHING;

INSERT INTO puestos (id_puesto, nombre_puesto, descripcion, nivel, salario_base)
VALUES (4, 'Asistente', 'Apoyo administrativo', 'Bajo', 9000.00)
ON CONFLICT (id_puesto) DO NOTHING;

-- Insertar usuarios
INSERT INTO usuarios (id_usuario, nombre, correo, telefono, fecha_nacimiento, id_puesto)
VALUES 
(1, 'Juan Pérez', 'juan.perez1@example.com', '1234567890', '1985-01-15', 1),
(2, 'Ana Gómez', 'ana.gomez2@example.com', '1234567891', '1990-03-22', 2),
(3, 'Luis Martínez', 'luis.martinez3@example.com', '1234567892', '1988-07-10', 2),
(4, 'María López', 'maria.lopez4@example.com', '1234567893', '1992-11-05', 3),
(5, 'Carlos Ruiz', 'carlos.ruiz5@example.com', '1234567894', '1980-06-25', 4),
(6, 'Sofía Castro', 'sofia.castro6@example.com', '1234567895', '1995-02-18', 2),
(7, 'David Ramírez', 'david.ramirez7@example.com', '1234567896', '1983-09-09', 3),
(8, 'Elena Ortega', 'elena.ortega8@example.com', '1234567897', '1991-05-03', 2),
(9, 'Miguel Torres', 'miguel.torres9@example.com', '1234567898', '1993-12-14', 2),
(10, 'Laura Sánchez', 'laura.sanchez10@example.com', '1234567899', '1987-08-01', 3),
(11, 'Pedro Morales', 'pedro.morales11@example.com', '1234567890', '1986-04-17', 4),
(12, 'Clara Hernández', 'clara.hernandez12@example.com', '1234567891', '1994-06-30', 2),
(13, 'Jorge Rojas', 'jorge.rojas13@example.com', '1234567892', '1981-03-25', 3),
(14, 'Valeria Peña', 'valeria.pena14@example.com', '1234567893', '1992-01-09', 4),
(15, 'Andrés Romero', 'andres.romero15@example.com', '1234567894', '1989-10-12', 2),
(16, 'Camila Paredes', 'camila.paredes16@example.com', '1234567895', '1997-11-19', 2),
(17, 'Ricardo Vargas', 'ricardo.vargas17@example.com', '1234567896', '1984-07-23', 3),
(18, 'Daniela Flores', 'daniela.flores18@example.com', '1234567897', '1996-03-01', 4),
(19, 'Héctor Serrano', 'hector.serrano19@example.com', '1234567898', '1982-02-11', 2),
(20, 'Patricia Vega', 'patricia.vega20@example.com', '1234567899', '1990-09-05', 3)
ON CONFLICT (id_usuario) DO NOTHING;

-- Insertar credenciales
INSERT INTO autenticacion (id_credencial, id_usuario, username, password_hash)
VALUES 
(1, 1, 'juan.perez1', 'hash_juan_perez'),
(2, 2, 'ana.gomez2', 'hash_ana_gomez'),
(3, 3, 'luis.martinez3', 'hash_luis_martinez'),
(4, 4, 'maria.lopez4', 'hash_maria_lopez'),
(5, 5, 'carlos.ruiz5', 'hash_carlos_ruiz'),
(6, 6, 'sofia.castro6', 'hash_sofia_castro'),
(7, 7, 'david.ramirez7', 'hash_david_ramirez'),
(8, 8, 'elena.ortega8', 'hash_elena_ortega'),
(9, 9, 'miguel.torres9', 'hash_miguel_torres'),
(10, 10, 'laura.sanchez10', 'hash_laura_sanchez'),
(11, 11, 'pedro.morales11', 'hash_pedro_morales'),
(12, 12, 'clara.hernandez12', 'hash_clara_hernandez'),
(13, 13, 'jorge.rojas13', 'hash_jorge_rojas'),
(14, 14, 'valeria.pena14', 'hash_valeria_pena'),
(15, 15, 'andres.romero15', 'hash_andres_romero'),
(16, 16, 'camila.paredes16', 'hash_camila_paredes'),
(17, 17, 'ricardo.vargas17', 'hash_ricardo_vargas'),
(18, 18, 'daniela.flores18', 'hash_daniela_flores'),
(19, 19, 'hector.serrano19', 'hash_hector_serrano'),
(20, 20, 'patricia.vega20', 'hash_patricia_vega')
ON CONFLICT (id_credencial) DO NOTHING;