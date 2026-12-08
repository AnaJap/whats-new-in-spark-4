# One image for every service: JupyterLab, the Spark master and workers, and the Spark Connect server.
# Multi-arch: works on Apple Silicon (arm64) and Intel/AMD (amd64).
FROM astral/uv:0.13.10 AS uv

FROM python:3.11.18-slim-bookworm

# Java 17 runs both Spark 4.3 (needs 17/21/25) and Spark 3.5 (needs 8/11/17).
RUN apt-get update \
 && apt-get install -y --no-install-recommends openjdk-17-jre-headless procps \
 && rm -rf /var/lib/apt/lists/* \
 && ln -s "/usr/lib/jvm/java-17-openjdk-$(dpkg --print-architecture)" /usr/lib/jvm/java-17

ENV JAVA_HOME=/usr/lib/jvm/java-17 \
    SPARK_CONF_DIR=/opt/spark-conf \
    PATH=/opt/venvs/spark4/bin:$PATH \
    PYTHONDONTWRITEBYTECODE=1

COPY --from=uv /uv /usr/local/bin/uv
COPY requirements/ /tmp/requirements/

# Three separate Python environments. They're installed in one step with
# hard links from one cache, so packages that are identical in two
# environments (pandas, pyarrow, ...) are stored on disk only once.
RUN export UV_CACHE_DIR=/tmp/uv-cache UV_LINK_MODE=hardlink UV_PYTHON=/usr/local/bin/python3.11 \
 && uv venv /opt/venvs/spark4 \
 && uv pip install --python /opt/venvs/spark4 -r /tmp/requirements/spark4.txt \
 && uv venv /opt/venvs/spark4-client \
 && uv pip install --python /opt/venvs/spark4-client -r /tmp/requirements/client.txt \
 && uv venv /opt/venvs/spark35 \
 && uv pip install --python /opt/venvs/spark35 -r /tmp/requirements/spark35.txt \
 && rm -rf /tmp/uv-cache /tmp/requirements

# Kernels: "Spark 4.3 (PySpark)", "Spark 3.5 (PySpark)", "Spark 4.3 thin client".
# Remove the generic "Python 3" kernel so notebooks can't pick the wrong one.
COPY kernels/ /usr/local/share/jupyter/kernels/
RUN rm -rf /opt/venvs/spark4/share/jupyter/kernels/python3
COPY conf/ /opt/spark-conf/
COPY labtools/ /opt/labtools/
# Spark 4.3 settings by default; the Spark 3.5 kernel points at /opt/spark-conf/spark35 instead.
ENV SPARK_CONF_DIR=/opt/spark-conf/spark4

RUN useradd --create-home --uid 1000 lab \
 && mkdir -p /home/lab/notebooks /tmp/lab /tmp/spark-work \
 && chown -R lab:lab /home/lab /tmp/lab /tmp/spark-work
USER lab
WORKDIR /home/lab/notebooks

EXPOSE 8888 4040 7077 8080 15002
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", \
     "--ServerApp.root_dir=/home/lab/notebooks", \
     "--IdentityProvider.token=", "--ServerApp.password=", \
     "--KernelSpecManager.ensure_native_kernel=False", \
     "--MappingKernelManager.default_kernel_name=spark4"]
