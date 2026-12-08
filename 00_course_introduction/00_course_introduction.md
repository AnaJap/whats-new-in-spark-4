# What's new in Apache Spark 4: course introduction

This course is a hands-on tour of the most important new features in Apache Spark 4, from release 4.0 to 4.3. It is meant for people who already know Spark 3 and PySpark basics (DataFrames, Spark SQL, a little Structured Streaming) and want to know what changed and why it matters.

The hands-on course is about batch processing: ten Jupyter notebooks, one per major feature, plus an eleventh with shorter examples of smaller batch features. New streaming features are explained in theory, without notebooks. Every notebook has the same shape:

1. **A short explanation** of the feature in plain words, with one or two links to the official documentation or a blog post.
2. **Section 1: how to use it in Spark 4**, with small examples that run on toy data created inside the notebook.
3. **Section 2: how it was done in Spark 3**, running on a real Spark 3.5 installation so you can compare the old way and the new way side by side. When something was simply not possible in Spark 3, the notebook shows the error Spark 3 gives.

## Spark 4 in one minute

Spark 4 is not a single release but a series. Each one adds to the last:

| Release | When | Size | Headline |
|---|---|---|---|
| 4.0.0 | May 2025 | ~5,100 issues, 390+ contributors | The big jump: Spark Connect matures, ANSI SQL by default, VARIANT type, SQL pipe syntax, Python Data Source API, collations |
| 4.1.0 | December 2025 | ~1,800 issues, 230+ contributors | Spark Declarative Pipelines, SQL scripting and VARIANT become generally available, Arrow-native Python UDFs, first Real-Time Mode for streaming |
| 4.2.0 | July 2026 | ~1,700 issues, 250+ contributors | Geospatial types, Change Data Capture, Arrow-optimized Python UDFs on by default, a modernized Spark UI |
| 4.3.0 | 30 October 2026 | ~1,100 issues, 210+ contributors | Stateful Real-Time Mode, history tracking (SCD Type 2) in pipelines, editing VARIANT values, faster queries on small data. It also starts a quarterly release rhythm. |

The course uses **Spark 4.3.0**, the latest release when it was written (November 2026).

Some changes are about the platform rather than features: Spark 4 needs Java 17 or newer (4.3 supports Java 17, 21 and 25), uses only Scala 2.13, and Spark 4.3 needs Python 3.11 or newer.

## The ten features, ranked by how much they matter

Each has its own hands-on notebook.

1. **Spark Connect and the lightweight Python client.** Your program becomes a small client that sends query plans to a Spark server over the network. The client package, `pyspark-client`, is about 10 MB installed and needs no Java, while full PySpark is about 500 MB. This changes how Spark is deployed and used: from laptops, IDEs, web services and small containers.
2. **ANSI SQL mode on by default.** Invalid operations, such as a bad cast, division by zero or a number overflow, now raise an error instead of quietly returning NULL or a wrong number. This is the change most likely to break existing Spark 3 jobs after an upgrade, and also the one most likely to catch real data bugs.
3. **The VARIANT type.** A column type for JSON-like data with no fixed schema, stored in a fast binary format. You no longer have to choose between flexible-but-slow JSON strings and fast-but-rigid structs.
4. **Spark Declarative Pipelines.** You declare which tables should exist and how each one is computed; Spark works out the order, runs the steps, and processes only new data in incremental steps.
5. **The Python Data Source API.** You can write your own `spark.read.format("...")` connector in plain Python. Before, real connectors had to be written in Scala or Java.
6. **Python UDTFs and Arrow-native Python functions.** Python functions that return whole tables, and Python functions that work on Apache Arrow batches directly, which is much faster than row-by-row Python.
7. **SQL pipe syntax.** Write SQL as a chain of steps read top to bottom, `FROM table |> WHERE ... |> AGGREGATE ...`, instead of nested subqueries.
8. **SQL scripting, session variables and SQL functions.** Loops, IF statements, variables and error handlers inside SQL itself.
9. **Change Data Capture (CDC).** Reading a table's row-level changes (the `CHANGES` clause) and applying a feed of change events to a table automatically (Auto CDC in pipelines). Both need a table format, such as Apache Iceberg, that implements Spark's new interfaces, and none supports Spark 4.3 yet. So the notebook runs the features to show what they need, explains why Spark ships the interface first, and does the same work by hand.
10. **String collations.** Case-insensitive and accent-insensitive text comparison, sorting and grouping, set once per column instead of wrapping everything in `lower()`.

## Two additional parts

- **More new batch features (notebook 11).** A hands-on tour of smaller additions, one short example each: recursive queries, `QUALIFY`, `ASOF JOIN`, vector functions and the `NEAREST BY` join, `JSON_TABLE` and `UNNEST`, geospatial types, the TIME type, nanosecond timestamps and a few new functions.
- **Streaming in Spark 4 (theory only).** The hands-on part of the course is about batch processing. New streaming features, such as `transformWithState`, reading streaming state as a table, and Real-Time Mode, are explained in words, without notebooks.

## How the lab environment works

Everything runs in Docker on the learner's computer (a separate short part, "The lab environment", explains it in more detail):

- **JupyterLab**, where the notebooks run.
- **A small Spark 4.3 cluster**: one master and two workers. Every Spark 4 session gets four small executors (one CPU core and 512 MB of memory each), so you can see work being spread across a real cluster.
- **A Spark Connect server**, a long-running Spark 4.3 server that clients connect to over the network. Notebook 1 uses it.

Each notebook runs on a Spark 4.3 kernel. The "Spark 3 way" cells start with a special line, `%%spark3`, that sends the cell to a separate Spark 3.5 kernel and shows its output in the same notebook, so the old and new versions sit next to each other. A similar line, `%%client`, sends a cell to a Python environment that has only the thin Spark Connect client installed.

## Things the course found that differ from the release notes

While the notebooks were being built and tested on Spark 4.3.0:

- `CONTINUE` error handlers in SQL scripts still have to be switched on with the setting `spark.sql.scripting.continueHandlerEnabled`.
- Switching a Python script to Spark Connect with `spark-submit --conf spark.api.mode=connect` does not work; the `SPARK_API_MODE` environment variable or the session builder option does.
- Declarative Pipelines need a catalog that remembers tables between runs. With Spark's default in-memory catalog, the second run of a pipeline fails.

## The notebooks

| # | Notebook | Feature |
|---|---|---|
| 1 | 01_spark_connect | Spark Connect and the lightweight Python client |
| 2 | 02_ansi_mode | ANSI SQL mode on by default |
| 3 | 03_variant | The VARIANT type |
| 4 | 04_declarative_pipelines | Spark Declarative Pipelines |
| 5 | 05_python_data_sources | Python Data Source API |
| 6 | 06_python_udtfs_and_arrow_udfs | Python UDTFs and Arrow-native functions |
| 7 | 07_sql_pipe_syntax | SQL pipe syntax |
| 8 | 08_sql_scripting | SQL scripting, variables and SQL functions |
| 9 | 09_change_data_capture | Change Data Capture |
| 10 | 10_collations | String collations |
| 11 | 11_more_batch_features | More new batch features, in brief |
| – | Streaming in Spark 4 (theory, no notebook) | transformWithState, state reader, Real-Time Mode and more |
