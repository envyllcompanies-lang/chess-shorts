set -e
sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg zstd jq ${1:-}
pip install -q playwright numpy scipy opencv-python-headless chess; python3 -m playwright install --with-deps chromium
mkdir -p out auto games voices/raw
