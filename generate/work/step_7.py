import sys

name = sys.argv[1]
file_name = f"trained_models/{name}/tflite_stream_state_internal_quant/stream_state_internal_quant.tflite"

from tflite_micro.python.tflite_micro import runtime

interp = runtime.Interpreter.from_file(file_name)

interp.print_allocations()
