# Директория назначения
OUTPUT_DIR = "audioset_dear_positive"

wake_word = "Дорогая"

# Вариации написания для разных интонаций
VARIATIONS1 = [
    f"{wake_word}",
    f"{wake_word}!",
    f"{wake_word}?",
    f"{wake_word},",
    f"{wake_word}...",
]

wake_word = "Дорогой"

# Вариации написания для разных интонаций
VARIATIONS2 = [
    f"{wake_word}",
    f"{wake_word}!",
    f"{wake_word}?",
    f"{wake_word},",
    f"{wake_word}...",
]

VARIATIONS = VARIATIONS1 + VARIATIONS2

import step_3

step_3.run(OUTPUT_DIR, VARIATIONS)
