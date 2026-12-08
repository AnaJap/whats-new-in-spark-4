# The lab environment: how the course runs on your computer

This document describes the practical setup behind the course *What's new in Apache Spark 4*. Everything runs locally in Docker, so nothing has to be installed except Docker Desktop.

## Why Docker

Spark needs Java, the right Python version and many libraries, and this course needs two Spark versions side by side (4.3 and 3.5). Docker packages all of that into one image, so every learner gets exactly the same, tested setup, and removing it leaves the computer clean.

## What's inside: five containers from one image

All five containers are started from the same image, `spark4-lab:4.3.0` (Python 3.11, Java 17, Spark 4.3.0 and Spark 3.5.10). They are described in one file, `docker-compose.yml`, and started together.

| Container | Role |
|---|---|
| `spark-master` | The master of a small Spark 4.3 cluster. It keeps track of the workers and hands out resources to applications. |
| `spark-worker-1`, `spark-worker-2` | Two workers, each offering 6 CPU cores and 3 GB of memory. The executors (the processes that do the actual work) run here. |
| `spark-connect` | A long-running Spark Connect server. Notebook 1 connects to it over the network, the way a real application would connect to a shared Spark service. |
| `jupyter` | JupyterLab, where the notebooks run. The notebook's Spark *driver* (the process that plans the work) runs here. |

**Executors.** Every Spark 4 application gets four small executors, each with 1 CPU core and 512 MB of memory, two on each worker. Each notebook prints this when it starts: `spark://spark-master:7077 | 4 executors`. The cluster has room for three applications at the same time: the Spark Connect server plus two notebooks. A third notebook waits until one of the others is shut down.

**Shared storage.** Because the executors run in other containers than the driver, files the notebooks write (tables, checkpoints, pipeline projects) go to a shared Docker volume mounted at `/tmp/lab` in every container.

## Three kernels, and comparing Spark 4 with Spark 3

JupyterLab has three kernels (Python environments):

- **Spark 4.3 (PySpark)**: every notebook runs on this one, on the cluster.
- **Spark 3.5 (PySpark)**: used for the "how it was done in Spark 3" sections. It runs in local mode inside the Jupyter container, because a Spark 4.3 cluster cannot run Spark 3.5 applications.
- **Spark 4.3 thin client**: only the small `pyspark-client` package, with no Spark engine, used in notebook 1.

A cell that starts with `%%spark3` is sent to the Spark 3.5 kernel, and its output appears under the cell in the same notebook. `%%client` does the same for the thin client. This is how each notebook shows the old way and the new way side by side. The two kernels do not share variables.

## Using it

- **Start:** `docker compose up -d` in the course folder. The first start builds the image, which downloads about 1 GB; later starts take about 15 seconds.
- **Open:** JupyterLab at http://localhost:8888. Spark's web pages: the cluster at http://localhost:8080, a notebook's Spark job page at http://localhost:4040, the Spark Connect server's at http://localhost:4050.
- **Stop:** `docker compose down`. The notebooks are kept, because they live in the course folder on your computer.
- **Run every notebook automatically:** `./scripts/run-all-notebooks.sh`. It runs each notebook from top to bottom inside the container and stops at the first error. A full run takes about 4 minutes.
- **Needs:** Docker Desktop, about 3 GB of disk, and about 6 GB of memory for Docker if two notebooks run at once.

All ports are only reachable from the learner's own computer.
