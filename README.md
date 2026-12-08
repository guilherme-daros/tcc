# Trabalho de Conclusão de Curso — Engenharia Eletrônica (UFSC)

**Uma Análise da Eficiência Energética do Processamento em um Dispositivo IoT versus Processamento em um Servidor**

Este repositório unifica o código de firmware, os dados experimentais, os scripts de modelagem e análise energética, o texto da monografia e o material dos slides desenvolvidos para o Trabalho de Conclusão de Curso submetido ao Departamento de Engenharia Elétrica e Eletrônica da Universidade Federal de Santa Catarina (UFSC) para a obtenção do título de Bacharel em Engenharia Eletrônica.

## Sobre o Trabalho

O trabalho compara duas arquiteturas para aplicações de sensoriamento em dispositivos alimentados a bateria: uma arquitetura tradicional, na qual os dados coletados são transmitidos via rede sem fio para processamento em um servidor central, e uma arquitetura com processamento na borda (*edge computing*), em que algoritmos de aprendizado de máquina são executados localmente no microcontrolador para reduzir transmissões e melhorar a eficiência energética. Os experimentos utilizam o **Raspberry Pi Pico W (RP2040)**, **Bluetooth Low Energy (BLE)** e **TensorFlow Lite for Microcontrollers (TFLM)**.

- **Autor:** Guilherme Henrique Paggi Daros
- **Orientador:** Prof. Richard Demo Souza, Dr. (UFSC)
- **Coorientador:** Elço João dos Santos Júnior
- **Defesa:** 20 de fevereiro de 2024
- **Banca avaliadora:**
  - Prof. Richard Demo Souza, Dr. (UFSC) — Orientador
  - Prof. Glauber Gomes de Oliveira Brante, Dr. (UTFPR)
  - Prof. Walter Pereira Carpes Junior, Dr. (UFSC)

## Estrutura do Repositório

```text
.
├── firmware/   # Aplicações embarcadas para Raspberry Pi Pico W (CMake, Pico SDK, BLE, TFLM)
├── analysis/   # Dados experimentais (CSV) e scripts Python de modelagem e geração de gráficos
├── thesis/     # Texto completo da monografia em LaTeX (padrão UFSC / abnTeX2)
└── slides/     # Material da apresentação de defesa em LaTeX Beamer
```

| Módulo | Descrição | Documentação |
| --- | --- | --- |
| `firmware/` | Aplicações de teste, baseline e proposta final em C/C++ com CMake e bibliotecas embarcadas | [firmware/README.md](firmware/README.md) |
| `analysis/` | Medições de corrente/tensão coletadas em bancada e scripts Python de análise energética | [analysis/README.md](analysis/README.md) |
| `thesis/` | Fonte LaTeX da monografia entregue, bibliografia, figuras e classe `ufsc-thesis` | [thesis/README.md](thesis/README.md) |
| `slides/` | Tema LaTeX Beamer utilizado na defesa | [slides/README.md](slides/README.md) |

## Primeiros Passos

### Submódulos do Firmware

O projeto de firmware utiliza submódulos Git (`pico-sdk`, `pico-extras` e `freertos`). Ao clonar o repositório, inicialize os submódulos com:

```bash
git submodule update --init --recursive
```

### Compilação e Execução

Consulte o `README.md` de cada diretório para instruções detalhadas de compilação do firmware, execução dos scripts de análise e compilação do documento LaTeX.
