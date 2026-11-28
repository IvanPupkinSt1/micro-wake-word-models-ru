FROM python:3.10-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# 1. Установка Python 3.10, pip, SSH, nano и аудиобиблиотек
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        openssh-server \
        nano \
        git \
        curl \
        wget \
        ffmpeg \
        libsndfile1 \
        build-essential && \
    ln -sf /usr/bin/python3.10 /usr/bin/python && \
    mkdir -p /var/run/sshd && \
    rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir --upgrade pip setuptools wheel

WORKDIR /app

# 3. Установка microWakeWord 
RUN git clone https://github.com/kahrendt/microWakeWord.git && \
    pip install --no-cache-dir -e ./microWakeWord

# 4. Установка генератора синтетических сэмплов (Piper)
RUN git clone https://github.com/rhasspy/piper-sample-generator.git && \
    pip install --no-cache-dir -e ./piper-sample-generator

RUN pip install tensorboard tflite_micro "pytorch-lightning==1.9.5" "torchmetrics==0.11.4" "setuptools==69.5.1" \
    "audiomentations==0.37.0" "ml_dtypes==0.5.1" "datasets==2.21.0" "numpy==1.26.4"

# 2. Настройка SSH-доступа
RUN echo 'root:123' | chpasswd && \
    sed -i 's/#PermitRootLogin prohibit-password/PermitRootLogin yes/' /etc/ssh/sshd_config && \
    sed -i 's/#PasswordAuthentication yes/PasswordAuthentication yes/' /etc/ssh/sshd_config

WORKDIR /work

EXPOSE 22

# Запускаем SSH-сервер
# Запускаем интерактивную оболочку по умолчанию
CMD ["sh", "-c", "/usr/sbin/sshd && bash"]
