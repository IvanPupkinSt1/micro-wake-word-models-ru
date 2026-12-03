# 1. Проверяем количество сэмплов и размер файлов в позитивном и негативном датасетах
python3 -c "
from mmap_ninja.ragged import RaggedMmap
for split in ['training', 'validation', 'testing']:
    for name in ['audioset_dear_positive_augmented', 'audioset_dear_negative_augmented']:
        try:
            m = RaggedMmap(f'{name}/{split}/wakeword_mmap')
            print(f'{name}/{split}/wakeword_mmap: {len(m)} сэмплов, форма первого: {m[0].shape}')
        except Exception as e:
            print(f'{name}/{split}/wakeword_mmap: ОШИБКА ({e})')
"
