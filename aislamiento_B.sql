USE banco_g7;
-- B1: mientras A tiene UPDATE sin confirmar. Debe leerse el saldo confirmado.
SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED;
SELECT saldo FROM cuentas WHERE id=3;
-- B2a: antes de la inserción de A.
SET SESSION TRANSACTION ISOLATION LEVEL REPEATABLE READ;
START TRANSACTION;
SELECT COUNT(*) FROM prueba_fantasma; -- esperado: 1
-- B2b: después de la inserción de A.
SELECT COUNT(*) FROM prueba_fantasma; -- esperado: 1
COMMIT;
SELECT COUNT(*) FROM prueba_fantasma; -- esperado: 2
