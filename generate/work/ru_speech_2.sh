python3 -c "
import os, soundfile as sf, numpy as np
from datasets import load_dataset

os.makedirs('audioset/ru_eval_wav', exist_ok=True)
#ds = load_dataset('bond005/sberdevices_golos_100h_farfield', split='test', streaming=True)
ds = load_dataset('bond005/sberdevices_golos_10h_crowd', split='test')

# Склеиваем по 200 записей в длинные 15-минутные треки (всего ~2.5 часа аудио)
chunk, chunk_idx, total_sec = [], 0, 0
for i, item in enumerate(ds):
    arr = item['audio']['array']
    sr = item['audio']['sampling_rate']
    chunk.append(arr)
    total_sec += len(arr) / sr
    if len(chunk) >= 200:
        sf.write(f'audioset/ru_eval_wav/ru_stream_{chunk_idx:02d}.wav', np.concatenate(chunk), sr)
        chunk, chunk_idx = [], chunk_idx + 1
    if total_sec >= 36000: # 10 часа (36000 секунд)
        break
print(f'Готово! Записано {total_sec/3600:.2f} ч русской речи в {chunk_idx} файлах.')
"
