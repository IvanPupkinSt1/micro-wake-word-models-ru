import os
from pathlib import Path
import subprocess
import sys

def run(OUTPUT_DIR, VARIATIONS):
  # === НАСТРОЙКИ ===
  MODELS = [
      "models/ru_RU-irina-medium.pt",
      "models/ru_RU-ruslan-medium.pt",
  ]

  OUTPUT_DIR = Path(OUTPUT_DIR)

  SAMPLES_PER_MODEL = 2000  # Сколько всего файлов сделать для каждой модели
  BATCH_SIZE = 5  # Размер батча (для CPU оптимально 5–10)

  # Параметры скорости и интонации
  LENGTH_SCALES = ["0.85", "0.95", "1.0", "1.05", "1.15"]
  NOISE_SCALES = ["0.5", "0.667", "0.85"]
  NOISE_SCALE_WS = ["0.6", "0.8", "1.0"]
  # =================

  OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

  # Отключаем блокировку weights_only в PyTorch 2.6+
  env = os.environ.copy()
  env["TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD"] = "1"

  # Продолжаем нумерацию, если в папке уже есть файлы
  file_counter = len(list(OUTPUT_DIR.glob("*.wav")))
  samples_per_variation = max(1, SAMPLES_PER_MODEL // len(VARIATIONS))

  for model_path in MODELS:
    model_file = Path(model_path)
    if not model_file.exists():
      print(f"[Пропуск] Файл модели не найден: {model_file}")
      continue

    print(
        f"\n=== Модель: {model_file.name} (по {samples_per_variation} шт. на"
        " вариацию) ==="
    )

    for idx, phrase in enumerate(VARIATIONS, start=1):
      print(f"  [{idx}/{len(VARIATIONS)}] Интонация: '{phrase}'")

      temp_dir = OUTPUT_DIR / "temp_batch"
      temp_dir.mkdir(parents=True, exist_ok=True)

      cmd = [
          sys.executable,
          "-m",
          "piper_sample_generator",
          phrase,
          "--model",
          str(model_file),
          "--max-samples",
          str(samples_per_variation),
          "--batch-size",
          str(BATCH_SIZE),
          "--max-speakers",
          "1",
          "--output-dir",
          str(temp_dir),
          "--length-scales",
          *LENGTH_SCALES,
          "--noise-scales",
          *NOISE_SCALES,
          "--noise-scale-ws",
          *NOISE_SCALE_WS,
      ]

      subprocess.run(cmd, env=env, check=True)

      # Переносим готовые файлы в общую папку со сквозной нумерацией
      for wav_file in sorted(temp_dir.glob("*.wav")):
        new_name = OUTPUT_DIR / f"pos_{file_counter:06d}_{model_file.stem}.wav"
        wav_file.replace(new_name)
        file_counter += 1

      temp_dir.rmdir()

  print(f"\nГотово! Всего семплов в {OUTPUT_DIR}: {file_counter}")
