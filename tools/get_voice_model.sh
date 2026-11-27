#!/bin/sh
# Downloads the Kokoro-82M ONNX model + voice pack (about 350 MB, Apache-2.0) into tools/.
set -e
cd "$(dirname "$0")"
BASE=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f kokoro-v1.0.onnx ] || curl -L -o kokoro-v1.0.onnx "$BASE/kokoro-v1.0.onnx"
[ -f voices-v1.0.bin ] || curl -L -o voices-v1.0.bin "$BASE/voices-v1.0.bin"
ls -la kokoro-v1.0.onnx voices-v1.0.bin
