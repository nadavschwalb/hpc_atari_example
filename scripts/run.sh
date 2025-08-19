#!/bin/bash

# Job name:
#SBATCH --job-name=hpc_atari
#
# Partition - This is the queue it goes in:
#SBATCH --partition=hpc
#
# Where to send email (optional). Replace the username with yours.
#SBATCH --mail-user=nadav.schwalb@acfr.usyd.edu.au
#
# Number of nodes you need per job:
#SBATCH --nodes=1
#
# Memory needed for the jobs.  Try very hard to make this accurate.  DEFAULT = 4gb
#SBATCH --mem=4gb
#
# Number of tasks (one for each CPU desired for use case) (example):
#SBATCH --ntasks=1
#
# Processors per task:
#SBATCH --cpus-per-task=8
#
#SBATCH --gres=gpu:L4:2
#
# Standard output and error log
#SBATCH --output=hpc_atari_%j.log

## set the environment variables for the container
#SBATCH --export=ALL,N_ENVS=32,N_STEPS=4096,BATCH_SIZE_MULTIPLIER=4,TIMESTEPS=500000,VERSION=0.0.1,PYTHONUNBUFFERED=1

# make sure mount directories exist
mkdir -p $HOME/hpc_atari/logs
mkdir -p $HOME/hpc_atari/outputs

IMAGE="$HOME/hpc_atari+latest.sqsh"

srun --container-image="$IMAGE" \
  --container-mounts=$HOME/hpc_atari/logs:/tmp/logs,$HOME/hpc_atari/outputs:/tmp/outputs \
  /bin/bash /workspace/entrypoint.sh