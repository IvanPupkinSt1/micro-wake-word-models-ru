python3 -c "
import os, soundfile as sf
from datasets import load_dataset

os.makedirs('audioset/ru_speech_wav', exist_ok=True)
ds = load_dataset('bond005/sberdevices_golos_10h_crowd', split='test')

for i, item in enumerate(ds):
    audio = item['audio']
    sf.write(f'audioset/ru_speech_wav/golos_{i:05d}.wav', audio['array'], audio['sampling_rate'])

print('Готово! Сохранено файлов:', len(ds))
"
