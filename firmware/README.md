# Firmware

Aplicações e bibliotecas embarcadas desenvolvidas em C/C++ para o **Raspberry Pi Pico W (RP2040)** utilizando CMake, Pico SDK, BTStack (Bluetooth Low Energy) e TensorFlow Lite for Microcontrollers (TFLM).

## Estrutura

```text
firmware/
├── CMakeLists.txt      # Configuração raiz do projeto CMake (alvo: pico_w)
├── apps/               # Aplicações de teste, baseline, beacon/proposta e medições isoladas
├── cmake/              # Módulos CMake (Pico SDK, Pico Extras, BLE, FreeRTOS, TFLM)
├── config/             # Cabeçalhos de configuração (btstack_config.h, FreeRTOSConfig.h)
├── lib/                # Bibliotecas de terceiros (submódulos e fontes TFLM/CMSIS-NN/FlatBuffers)
└── scripts/            # Script auxiliar de compilação em lote para múltiplos modelos
```

### Principais Aplicações em `apps/`

- `tcc_baseline`: aplicação de referência (transmissão dos dados sem inferência local).
- `tcc_beacon`: aplicação proposta com extração de atributos, inferência TFLM e transmissão via BLE *beacon*.
- `tcc_final`: versão integrada de desenvolvimento.
- `tcc_only_features` / `tcc_only_model`: aplicações isoladas para caracterização energética da extração de *features* e da inferência do modelo.
- `hello_*`: aplicações menores criadas durante o desenvolvimento para validar periféricos e bibliotecas isoladamente (BLE, TFLM, FreeRTOS, baixo consumo, etc.).

Para selecionar quais aplicações compilar, edite [apps/CMakeLists.txt](apps/CMakeLists.txt).

## Compilação

1. Inicialize os submódulos Git a partir da raiz do repositório:

```bash
git submodule update --init --recursive
```

2. Configure e compile o projeto com o toolchain ARM (`arm-none-eabi-gcc`) e CMake instalados:

```bash
cmake -S firmware -B firmware/build
cmake --build firmware/build -j
```

3. Para compilar todas as combinações de largura de camada, profundidade do modelo e janela de dados do `tcc_beacon`, utilize o script em `scripts/compile.py` após configurar `firmware/build`:

```bash
python3 firmware/scripts/compile.py
```

---

← [Voltar ao README principal](../README.md)
