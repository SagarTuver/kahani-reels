#!/bin/bash
# usage: ./setup.sh NN   (creates stories/NN from stories/talk if new, installs tools, downloads the voice)
set -e
cd "$(dirname "$0")"; ROOT=$PWD; N=$1
pip install --break-system-packages -q kokoro-onnx soundfile cairocffi scipy pillow fonttools
which ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
mkdir -p "$HOME/kokoro"; B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s "$HOME/kokoro/$f" ] || curl -fsSL -o "$HOME/kokoro/$f" $B/$f; done
if [ ! -d stories/$N ]; then mkdir -p stories/$N; cp stories/talk/*.py stories/$N/; fi
cd stories/$N; mkdir -p seg; ln -sfn "$HOME/kokoro" tts; ln -sfn "$ROOT/fonts" fonts
echo ready
