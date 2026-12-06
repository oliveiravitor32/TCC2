// GERADO por bancada/calibrar.py - nao edite a mao.
// Sessao 130 (bancada real),
// 2026-12-06T17:39:41.615246+00:00. Classe P3: 1,0 = 10.0 lx, piso = 5.0 lx.
// duty(1,0) = 2192 e duty(piso) = 1126 foram MEDIDOS (3.4.2).
#pragma once

struct PontoCalibracao { float nivel; int duty; };

const PontoCalibracao CALIBRACAO[] = {
  {0.0000f, 0},
  {0.0401f, 128},
  {0.1020f, 256},
  {0.1580f, 384},
  {0.2150f, 512},
  {0.2745f, 640},
  {0.3387f, 768},
  {0.3960f, 896},
  {0.4530f, 1024},
  {0.5000f, 1126},
  {0.5103f, 1152},
  {0.5733f, 1280},
  {0.6340f, 1408},
  {0.6900f, 1536},
  {0.7543f, 1664},
  {0.8126f, 1792},
  {0.8720f, 1920},
  {0.9292f, 2048},
  {0.9923f, 2175},
  {1.0000f, 2192}
};
const int N_CALIBRACAO = 20;
const int CALIBRACAO_SESSAO = 130;
