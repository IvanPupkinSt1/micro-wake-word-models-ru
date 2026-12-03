# Директория назначения
OUTPUT_DIR = "audioset_mydear_positive"

VARIATIONS = [
    "Моя дорогая",
    "Моя дорогая!",
    "Моя дорогая?",
    "Моя дорогая,",
    "Моя́ дорога́я!",
]

import step_3

step_3.run(OUTPUT_DIR, VARIATIONS)
