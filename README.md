# What's new in Spark 4 ⚡

**12 short video lectures · about 1.5 hours · from Spark 3 muscle memory to Spark 4 superpowers.**

You know Spark 3 and PySpark. Then Spark 4 showed up with a thin client, errors that actually tell you
something, a type for messy JSON, pipelines that order themselves, loops in SQL, and a pipe operator.
This course walks through all of it, one feature at a time, with real code and real outputs
(Spark 4.3.0, next to Spark 3.5.10 for the "how we used to do it" part).

Grab a coffee ☕ and **[watch in your browser ▶](https://anajap.github.io/whats-new-in-spark-4/)**, with subtitles.

<p align="center">
  <img src="assets/ana-lecture-02-ansi-errors.png" width="860"
       alt="Lecture 2: Ana next to a slide where four Spark queries fail with clear errors, the fourth one highlighted">
</p>

## Meet your instructors 👋

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/ana.png" width="170" alt="Ana, an animated character with long wavy brown hair in a pink hoodie"><br>
      <b>Ana</b><br>
      <sub>Takes the even-numbered lectures.<br>
      Will make you <i>love</i> an error message (see lecture 2).</sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/mariami.png" width="170" alt="Mariami, an animated character with long black hair, a yellow clip and a denim jacket"><br>
      <b>Mariami</b><br>
      <sub>Takes the odd-numbered lectures.<br>
      Has never met a nested subquery she didn't want to flatten.</sub>
    </td>
  </tr>
</table>

Both are animated, both are tireless, and neither has ever asked for a coffee break.
They take turns, so every lecture also comes in its own colour. 🎨

## The lineup 🎬

| # | Lecture | In one line | With | Length | |
|---|---|---|---|---|---|
| 0 | [Course introduction](00_course_introduction) | The Spark 4 releases, the ten features, and the lab | Ana | 5:19 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-00) · [⬇](00_course_introduction/00_course_introduction.mp4) |
| 1 | [Spark Connect and the thin Python client](01_spark_connect) | Your laptop talks, the cluster works | Mariami | 9:20 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-01) · [⬇](01_spark_connect/01_spark_connect.mp4) |
| 2 | [ANSI SQL mode is on by default](02_ansi_mode) | Bad data fails loudly now, instead of quietly turning into NULL | Ana | 7:52 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-02) · [⬇](02_ansi_mode/02_ansi_mode.mp4) |
| 3 | [The VARIANT type](03_variant) | JSON that keeps changing shape, stored fast | Mariami | 8:04 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-03) · [⬇](03_variant/03_variant.mp4) |
| 4 | [Spark Declarative Pipelines](04_declarative_pipelines) | Say which tables you want; Spark works out the order | Ana | 8:22 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-04) · [⬇](04_declarative_pipelines/04_declarative_pipelines.mp4) |
| 5 | [Python Data Source API](05_python_data_sources) | A real connector, in plain Python | Mariami | 8:50 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-05) · [⬇](05_python_data_sources/05_python_data_sources.mp4) |
| 6 | [Python UDTFs and Arrow-native functions](06_python_udtfs_and_arrow_udfs) | One row in, many rows out, and Arrow all the way | Ana | 8:14 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-06) · [⬇](06_python_udtfs_and_arrow_udfs/06_python_udtfs_and_arrow_udfs.mp4) |
| 7 | [SQL pipe syntax](07_sql_pipe_syntax) | Queries that read top to bottom, `\|>` by `\|>` | Mariami | 6:11 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-07) · [⬇](07_sql_pipe_syntax/07_sql_pipe_syntax.mp4) |
| 8 | [SQL scripting](08_sql_scripting) | Variables, loops and IFs, all in SQL | Ana | 7:16 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-08) · [⬇](08_sql_scripting/08_sql_scripting.mp4) |
| 9 | [Change data capture](09_change_data_capture) | Reading changes, and applying them: SCD Type 1 and 2 | Mariami | 8:23 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-09) · [⬇](09_change_data_capture/09_change_data_capture.mp4) |
| 10 | [String collations](10_collations) | `'Tbilisi' = 'TBILISI'`, finally | Ana | 5:52 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-10) · [⬇](10_collations/10_collations.mp4) |
| 11 | [More new batch features](11_more_batch_features) | `WITH RECURSIVE`, `QUALIFY`, `ASOF JOIN`, vectors and friends | Mariami | 9:03 | [▶ watch](https://anajap.github.io/whats-new-in-spark-4/#lecture-11) · [⬇](11_more_batch_features/11_more_batch_features.mp4) |

Each folder holds the video and the notebook it teaches, so you can watch and run the same code.
Lecture 0's folder has the course notes and the Docker lab instead.

## How a lecture goes 🗺️

1. **What it is**, and **why it matters**, in a minute or two.
2. **How to use it in Spark 4**: small examples, with the lines being talked about lighting up.
3. **How it was done in Spark 3**: the workarounds we all wrote, run on a real Spark 3.5. A little nostalgia, a lot of relief.
4. **Summary**, and where to dig deeper.

<p align="center">
  <img src="assets/mariami-lecture-03-variant.png" width="860"
       alt="Lecture 3: Mariami next to a slide that reads fields out of a VARIANT column, with one line highlighted">
</p>

## Watching tips 🍿

- **Subtitles** are also built into every downloaded video: in QuickTime, View → Subtitles; in VLC, the Subtitle menu.
- **In the browser:** the [course page](https://anajap.github.io/whats-new-in-spark-4/) plays every lecture, with subtitles on (the CC button switches them off).
- **Offline:** click **⬇** next to a lecture, then the download button (↓) at the top right; or clone the repo for all of them.
- Lectures stand on their own, but lecture 0 is a nice place to start: it explains the lab that every notebook runs in.

## Run the code yourself 🧪

Every example runs in a small Docker lab: JupyterLab, a Spark 4.3 cluster with two workers, a Spark Connect
server, and a Spark 3.5 kernel for the comparisons. All data is made up inside the notebooks.

You need Docker Desktop, about 3 GB of disk, and about 6 GB of memory for Docker. Then:

```bash
cd 00_course_introduction
mkdir -p notebooks && cp -n ../*/*.ipynb notebooks/   # the lab looks for the notebooks here
docker compose up -d                                  # the first start downloads about 1 GB
```

Open **http://localhost:8888** and pick a notebook. When you're done: `docker compose down`.
More about the lab, its ports and its kernels: [00_lab_environment.md](00_course_introduction/00_lab_environment.md).

## Questions? 💬

Ask the guild's subject matter experts, or the wider community, in **#data_engineering_guild_community** on Slack.

---

<sub>Made with <a href="https://github.com/AnaJap/lecture-video">lecture-video</a>, which turns notebooks into narrated lectures.
Apache Spark is a trademark of the Apache Software Foundation; this course is not affiliated with it.</sub>
