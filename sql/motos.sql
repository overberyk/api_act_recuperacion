SET NAMES utf8mb4;
DROP DATABASE IF EXISTS taller_motos;
CREATE DATABASE taller_motos CHARACTER SET utf8mb4;
USE taller_motos;

CREATE TABLE clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    cedula VARCHAR(20) NOT NULL UNIQUE,
    telefono VARCHAR(20),
    email VARCHAR(100) UNIQUE
);

CREATE TABLE motocicletas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    placa VARCHAR(10) NOT NULL UNIQUE,
    marca VARCHAR(50) NOT NULL,
    modelo VARCHAR(50) NOT NULL,
    anio INT NOT NULL CHECK (anio >= 1980),
    cliente_id INT NOT NULL,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
);

CREATE TABLE mecanicos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    especialidad VARCHAR(50) NOT NULL,
    telefono VARCHAR(20),
    activo BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE servicios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    descripcion VARCHAR(150) NOT NULL,
    fecha DATE NOT NULL,
    estado ENUM('PENDIENTE', 'EN_PROCESO', 'FINALIZADO') NOT NULL DEFAULT 'PENDIENTE',
    costo_mano_obra DECIMAL(10,2) NOT NULL CHECK (costo_mano_obra >= 0),
    moto_id INT NOT NULL,
    mecanico_id INT NOT NULL,
    FOREIGN KEY (moto_id) REFERENCES motocicletas(id),
    FOREIGN KEY (mecanico_id) REFERENCES mecanicos(id)
);

CREATE TABLE repuestos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL CHECK (precio > 0),
    stock INT NOT NULL DEFAULT 0 CHECK (stock >= 0)
);

CREATE TABLE servicio_repuestos (
    servicio_id INT NOT NULL,
    repuesto_id INT NOT NULL,
    cantidad INT NOT NULL CHECK (cantidad > 0),
    PRIMARY KEY (servicio_id, repuesto_id),
    FOREIGN KEY (servicio_id) REFERENCES servicios(id) ON DELETE CASCADE,
    FOREIGN KEY (repuesto_id) REFERENCES repuestos(id)
);

INSERT INTO clientes (nombre, cedula, telefono, email) VALUES
    ('Carlos Pérez', '1001001001', '3001112233', 'carlos@mail.com'),
    ('Marta Gómez', '1002002002', '3012223344', 'marta@mail.com'),
    ('Luis Fernández', '1003003003', '3023334455', 'luis@mail.com'),
    ('Andrea Ruiz', '1004004004', '3034445566', 'andrea@mail.com'),
    ('Jorge Castro', '1005005005', '3045556677', 'jorge@mail.com');

INSERT INTO motocicletas (placa, marca, modelo, anio, cliente_id) VALUES
    ('ABC12D', 'Yamaha', 'FZ 150', 2021, 1),
    ('DEF34G', 'Honda', 'CB 125', 2019, 1),
    ('GHI56J', 'Suzuki', 'Gixxer 150', 2022, 2),
    ('JKL78M', 'Bajaj', 'Pulsar NS200', 2020, 3),
    ('MNO90P', 'AKT', 'NKD 125', 2018, 4),
    ('PQR12S', 'Yamaha', 'MT-03', 2023, 5);

INSERT INTO mecanicos (nombre, especialidad, telefono) VALUES
    ('Ricardo Mora', 'Motor', '3101112233'),
    ('Sandra Vega', 'Eléctrico', '3112223344'),
    ('Pedro Núñez', 'Frenos y suspensión', '3123334455');

INSERT INTO servicios (descripcion, fecha, estado, costo_mano_obra, moto_id, mecanico_id) VALUES
    ('Cambio de aceite y filtro', '2026-11-10', 'FINALIZADO', 25000, 1, 1),
    ('Cambio de pastillas de freno', '2026-11-15', 'FINALIZADO', 30000, 3, 3),
    ('Revisión sistema eléctrico', '2026-11-20', 'EN_PROCESO', 40000, 2, 2),
    ('Cambio de kit de arrastre', '2026-11-25', 'PENDIENTE', 60000, 4, 1),
    ('Cambio de bujía', '2026-11-28', 'PENDIENTE', 15000, 5, 1),
    ('Ajuste de suspensión', '2026-12-01', 'PENDIENTE', 50000, 6, 3);

INSERT INTO repuestos (nombre, precio, stock) VALUES
    ('Aceite 20W50 1L', 28000, 40),
    ('Filtro de aceite', 15000, 25),
    ('Pastillas de freno', 35000, 15),
    ('Kit de arrastre', 120000, 8),
    ('Bujía NGK', 12000, 30),
    ('Batería 12V', 95000, 6);

INSERT INTO servicio_repuestos (servicio_id, repuesto_id, cantidad) VALUES
    (1, 1, 1),
    (1, 2, 1),
    (2, 3, 1),
    (3, 6, 1),
    (4, 4, 1),
    (5, 5, 1);
