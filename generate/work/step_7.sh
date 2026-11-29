#python3 step_7.py mar

python3 -c "
from tflite_micro.python.tflite_micro import runtime

model_path = 'trained_models/mar/tflite_stream_state_internal_quant/stream_state_internal_quant.tflite'
low, high = 1024, 250000

while low < high:
    mid = (low + high) // 2
    try:
        runtime.Interpreter.from_file(model_path, arena_size=mid)
        high = mid
    except RuntimeError:
        low = mid + 1

print('Минимальный tensor_arena_size:', low)
print('Для JSON (+1024 байт):', low + 1024)
"
