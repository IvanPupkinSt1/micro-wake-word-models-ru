python3 -c "
import os
from microwakeword.audio.clips import Clips
from microwakeword.audio.spectrograms import SpectrogramGeneration
from mmap_ninja.ragged import RaggedMmap

os.makedirs('audioset/ru_eval/testing_ambient/1_mmap', exist_ok=True)

clips = Clips(input_directory='audioset/ru_eval_wav', file_pattern='*.wav')
spec = SpectrogramGeneration(clips=clips, step_ms=10)

RaggedMmap.from_generator(
    out_dir='audioset/ru_eval/testing_ambient/1_mmap',
    sample_generator=spec.spectrogram_generator(),
    batch_size=100,
    verbose=True
)
print('Готово! Спектрограммы сохранены в audioset/ru_eval')
"
