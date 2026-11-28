# git -C /app/piper-sample-generator/piper_sample_generator/ diff > step_1_1.patch
git -C /app/piper-sample-generator/piper_sample_generator/ apply ./step_1_1.patch

# git -C /app/microWakeWord/microwakeword diff > step_1_2.patch
git -C /app/microWakeWord/microwakeword apply ./step_1_2.patch
