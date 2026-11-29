# Директория назначения
OUTPUT_DIR = "audioset_mar_positive"

wake_word = "Марфуша"

# Вариации написания для разных интонаций
VARIATIONS1 = [
    f"{wake_word}",
    f"{wake_word}!",
    f"{wake_word}?",
    f"{wake_word},",
    f"{wake_word}...",
]

VARIATIONS = VARIATIONS1

import step_3

step_3.run(OUTPUT_DIR, VARIATIONS)
