-- Alerta de comando sem confirmacao (item 6.14 da devolutiva da banca, D-50,
-- 05/12/2026). Comando publicado ha mais de 180 s (prazo do RNF03 e do
-- Caderno de Encargos 7.2.1) sem telemetria abre 'sem_confirmacao'. So amplia
-- o vocabulario de tipos; nenhuma linha existente muda.
BEGIN;

ALTER TABLE alerta_diagnostico DROP CONSTRAINT IF EXISTS alerta_diagnostico_tipo_check;
ALTER TABLE alerta_diagnostico ADD CONSTRAINT alerta_diagnostico_tipo_check
    CHECK (tipo IN ('falha_total', 'perda_controle', 'sem_confirmacao'));

COMMIT;
