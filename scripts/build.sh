# get project root directory
PROJECT_ROOT=$(dirname "$(dirname "$(realpath "$0")")")

# build the Docker image
docker build -t hpc_atari:latest "$PROJECT_ROOT"