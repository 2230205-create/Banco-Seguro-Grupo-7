-- Ejecutar por bloques en conexión A, coordinando con B.
USE banco_g7;
-- Prueba 1: ejecutar antes de B1.
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
START TRANSACTION;
UPDATE cuentas SET saldo=saldo+500 WHERE id=3;
-- Ejecutar B1 ahora. Después ejecutar:
ROLLBACK;
-- Prueba 2: ejecutar antes de B2.
CREATE TABLE IF NOT EXISTS prueba_fantasma(id INT PRIMARY KEY) ENGINE=InnoDB;
DELETE FROM prueba_fantasma;
INSERT INTO prueba_fantasma VALUES(1);
-- Ejecutar B2a ahora. Después ejecutar:
INSERT INTO prueba_fantasma VALUES(2);
-- Ejecutar B2b ahora.
