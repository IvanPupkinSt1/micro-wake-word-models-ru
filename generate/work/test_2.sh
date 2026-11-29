python3 -c "
import numpy as np
from mmap_ninja.ragged import RaggedMmap
m = RaggedMmap('audioset_dear_positive_augmented/training/wakeword_mmap')
# Смотрим среднюю энергию по 3 частям клипа (начало, середина, конец)
samples = np.array([m[i][:300] for i in range(100)])
print('Энергия 0.0-1.0с (начало):', samples[:, :100, :].mean())
print('Энергия 1.0-2.0с (середина):', samples[:, 100:200, :].mean())
print('Энергия 2.0-3.0с (конец):', samples[:, 200:300, :].mean())
"
