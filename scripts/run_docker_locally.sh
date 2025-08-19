#!/bin/bash

docker run --rm \
    --gpus all \
    --cpus 4 \
    --name hpc_atari \
    -p 6006:6006 \
    -v ./logs:/tmp/logs \
    -v ./outputs:/tmp/outputs \
    -e N_ENVS=4 \
    -e N_STEPS=4096 \
    -e BATCH_SIZE_MULTIPLIER=4 \
    -e TIMESTEPS=5000000 \
    -e VERSION=0.0.4 \
    hpc_atari:latest