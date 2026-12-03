python3 -m microwakeword.model_train_eval \
	--training_config training_parameters.yaml \
	--train 1 \
	--restore_checkpoint 0 \
	--test_tf_nonstreaming 0 \
	--test_tflite_nonstreaming 0 \
	--test_tflite_nonstreaming_quantized 0 \
	--test_tflite_streaming 0 \
	--test_tflite_streaming_quantized 1 \
	--use_weights "best_weights" \
	inception
