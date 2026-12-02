PRAGMA foreign_keys = ON;

CREATE TABLE clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono TEXT NOT NULL,
    correo TEXT NOT NULL UNIQUE,
    direccion TEXT NOT NULL
);

CREATE TABLE motocicletas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    placa TEXT NOT NULL UNIQUE,
    marca TEXT NOT NULL,
    modelo TEXT NOT NULL,
    anio INTEGER NOT NULL CHECK (anio >= 1900),
    cliente_id INTEGER NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);

CREATE TABLE mecanicos (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, telefono TEXT NOT NULL, especialidad TEXT NOT NULL);

CREATE TABLE servicios (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL UNIQUE, descripcion TEXT NOT NULL, precio REAL NOT NULL CHECK (precio >= 0));

CREATE TABLE repuestos (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL UNIQUE, stock INTEGER NOT NULL CHECK (stock >= 0), precio REAL NOT NULL CHECK (precio >= 0));

INSERT INTO clientes (nombre, telefono, correo, direccion) VALUES
('Carlos Perez', '3001234567', 'carlos@correo.com', 'Calle 45 #12-30'),
('Maria Gomez', '3009876543', 'maria@correo.com', 'Carrera 21 #8-15'),
('Luis Ramirez', '3015558899', 'luis@correo.com', 'Calle 70 #34-10'),
('Ana Torres', '3027771122', 'ana@correo.com', 'Avenida 5 #22-40'),
('Jorge Diaz', '3103334455', 'jorge@correo.com', 'Carrera 50 #9-60');

INSERT INTO motocicletas (placa, marca, modelo, anio, cliente_id) VALUES
('ABC12D', 'Yamaha', 'FZ 150', 2021, 1),
('DEF34G', 'Honda', 'CB 125', 2019, 1),
('GHI56J', 'Suzuki', 'GN 125', 2020, 2),
('JKL78M', 'AKT', 'NKD 125', 2022, 3),
('MNO90P', 'Bajaj', 'Pulsar 200', 2023, 4),
('QRS12T', 'Kawasaki', 'Ninja 400', 2022, 5);

INSERT INTO mecanicos (nombre, telefono, especialidad) VALUES
('Pedro Castro', '3111112233', 'Motor'),
('Andres Lopez', '3122223344', 'Frenos y suspension'),
('Camilo Ruiz', '3133334455', 'Sistema electrico'),
('Felipe Mora', '3144445566', 'Transmision');

INSERT INTO servicios (nombre, descripcion, precio) VALUES
('Cambio de aceite', 'Cambio de aceite y filtro', 45000),
('Ajuste de frenos', 'Revision y ajuste de frenos', 30000),
('Sincronizacion', 'Sincronizacion de motor', 80000),
('Cambio de kit de arrastre', 'Cadena, pinon y catalina', 120000),
('Revision electrica', 'Diagnostico del sistema electrico', 50000),
('Cambio de llantas', 'Montaje y balanceo de llantas', 60000);

INSERT INTO repuestos (nombre, stock, precio) VALUES
('Aceite 20W50 1L', 40, 28000),
('Filtro de aceite', 25, 15000),
('Pastillas de freno', 18, 35000),
('Bujia', 50, 12000),
('Cadena 428H', 10, 65000),
('Bateria 12V', 8, 150000);
