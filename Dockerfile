FROM pytorch/pytorch:2.3.1-cuda12.1-cudnn8-runtime

COPY docker /tmp

# Install system dependencies
RUN apt-get update && \
    xargs -a /tmp/apt-requirements.txt apt-get install -y

# Install Python dependencies
RUN python3 -m pip install --upgrade pip && \
    python3 -m pip install -r /tmp/pip-requirements.txt

WORKDIR /workspace

COPY docker/entrypoint.sh /workspace/entrypoint.sh
RUN chmod +x /workspace/entrypoint.sh
COPY src /workspace/src

ENTRYPOINT [ "/bin/bash", "/workspace/entrypoint.sh" ]