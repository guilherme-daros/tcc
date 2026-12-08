from pathlib import Path
import subprocess

FIRMWARE_DIR = Path(__file__).resolve().parent.parent
MODELS_CMAKE = FIRMWARE_DIR / "apps" / "tcc_beacon" / "src" / "models" / "CMakeLists.txt"
MAIN_CPP = FIRMWARE_DIR / "apps" / "tcc_beacon" / "main.cpp"
BUILD_DIR = FIRMWARE_DIR / "build"
IMAGES_DIR = FIRMWARE_DIR / "images"

line_width  = [4, 8, 16, 32, 64]
model_depth = [1, 2, 4, 8]
data_width  = [54, 108, 216, 432]

last_model = "lw4_md1"
last_dw = "54"

for lw in line_width:
    for md in model_depth:
        for dw in data_width:
            print(f"compiling lw{lw}_md{md}_{dw}.elf\n")

            with open(MODELS_CMAKE, "w+") as file:
                file.write(f'''target_sources(tcc_beacon PUBLIC ${{CMAKE_CURRENT_LIST_DIR}}/lw{lw}_md{md}.cc)''')

            with open(MAIN_CPP, "r") as file:
                data = file.read()
                data = data.replace(last_model, f"lw{lw}_md{md}")
            with open(MAIN_CPP, "w") as file:
                file.write(data)

            with open(MAIN_CPP, "r") as file:
                data = file.read()
                data = data.replace(last_dw, str(dw))
            with open(MAIN_CPP, "w") as file:
                file.write(data)

            subprocess.run(
                ["cmake", "--build", str(BUILD_DIR), "--config", "Release", "--target", "install", "-j", "10", "--"],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )

            subprocess.run(
                ["mv", str(IMAGES_DIR / "tcc_beacon.elf"), str(IMAGES_DIR / f"tcc_lw{lw}_md{md}_{dw}.elf")],
                stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )

            last_dw = str(dw)
            last_model = f"lw{lw}_md{md}"

