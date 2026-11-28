import pathlib
import sys

name = sys.argv[1]

ckpt_path = f"models/{name}.ckpt"
pt_path = f"models/{name}.pt"

print("Start for :", name)
print("    SRC :", ckpt_path)
print("    DST :", pt_path)

# Подменяем аргументы ДО импорта piper_train, чтобы обойти проверку --dataset-dir и --batch-size
sys.argv = [
    "convert.py",
    "--dataset-dir",
    ".",
    "--batch-size",
    "1",
]

import torch
from piper_train.vits.lightning import VitsModel

# Временный патч для загрузки Linux-чекпоинта на Windows

model = VitsModel.load_from_checkpoint(
      pathlib.Path(ckpt_path),
      weights_only=False,
      dataset=None,
      map_location=torch.device("cpu"),
  )

model.eval()

torch.save(model.model_g, pt_path)

print("Успешно сохранено:", pt_path)
