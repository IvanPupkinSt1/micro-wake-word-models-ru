# Директория назначения
OUTPUT_DIR = "audioset_dear_positive"

wake_word = "Дорогая"

# Вариации написания для разных интонаций
VARIATIONS = [
    f"{wake_word}",
    f"{wake_word}!",
    f"{wake_word}?",
    f"{wake_word},",
    f"{wake_word}...",
]

import step_3

step_3.run(OUTPUT_DIR, VARIATIONS)
