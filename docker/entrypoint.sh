#! /bin/bash
# This script is used to set up the entrypoint for the Docker container.

# start tensorboard detached in log directory
tensorboard --logdir=/tmp/logs --host=0.0.0.0 --port=6006 &

# run the main script
python3 /workspace/src/train_atari.py