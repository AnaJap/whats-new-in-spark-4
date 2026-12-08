"""Run a notebook cell in a *different* Jupyter kernel, and show its output here.

This is what lets one notebook compare Spark 4 and Spark 3 side by side:

    %load_ext side_kernel

    %%spark3
    # This cell runs in the "Spark 3.5 (PySpark)" kernel, a separate Python
    # process with PySpark 3.5 installed. Variables live in that process, so
    # later %%spark3 cells can use them.

    %%client
    # This cell runs in the "pyspark-client" kernel (Spark Connect only).

The other kernel is started the first time it's needed and stopped when this
notebook's kernel stops (or with %side_kernels_stop).
"""

import atexit
import os
import sys

from IPython.display import display
from jupyter_client.manager import KernelManager

ALIASES = {
    "spark3": "spark35",        # Spark 3.5 (PySpark)
    "client": "spark4-client",  # Spark 4.3 thin client (pyspark-client)
}

_kernels = {}


class SideKernelError(RuntimeError):
    """Raised when a cell fails in the other kernel, so the notebook stops there too."""


_KEEP = {"SPARK_CONNECT_URL"}  # SPARK_CONF_DIR comes from each kernel's own kernel.json


def _clean_env():
    """This kernel's environment minus anything PySpark set for *its* session.

    PySpark puts settings such as SPARK_REMOTE or SPARK_HOME into os.environ.
    The other kernel may run a different PySpark version, so it must not see them.
    """
    return {
        k: v for k, v in os.environ.items()
        if k in _KEEP or not k.upper().lstrip("_").startswith(("SPARK", "PYSPARK"))
    }


def _kernel(name):
    if name not in _kernels:
        # Local Unix sockets instead of TCP: private to this container, and no warnings.
        km = KernelManager(kernel_name=name, transport="ipc", ip=f"/tmp/side-kernel-{os.getpid()}-{name}")
        km.start_kernel(env=_clean_env())
        kc = km.client()
        kc.start_channels()
        kc.wait_for_ready(timeout=120)
        _kernels[name] = (km, kc)
    return _kernels[name][1]


def _show(msg):
    kind, content = msg["msg_type"], msg["content"]
    if kind == "stream":
        stream = sys.stdout if content["name"] == "stdout" else sys.stderr
        stream.write(content["text"])
        stream.flush()
    elif kind in ("display_data", "execute_result"):
        display(content["data"], raw=True, metadata=content.get("metadata") or {})
    elif kind == "error":
        sys.stderr.write("\n".join(content["traceback"]) + "\n")


def run_in(kernel_name, code):
    """Run `code` in the kernel called `kernel_name` and relay its output."""
    reply = _kernel(kernel_name).execute_interactive(code, output_hook=_show, timeout=None)
    content = reply["content"]
    if content["status"] == "error":
        raise SideKernelError(
            f"The cell failed in the '{kernel_name}' kernel: {content['ename']}: {content['evalue']}"
        )


def stop_all():
    while _kernels:
        _, (km, kc) = _kernels.popitem()
        try:
            kc.stop_channels()
            km.shutdown_kernel(now=True)
        except Exception:
            pass


atexit.register(stop_all)


def load_ipython_extension(ip):
    def make_magic(kernel_name):
        def magic(line, cell):
            run_in(kernel_name, cell)
        magic.__doc__ = f"Run this cell in the '{kernel_name}' kernel."
        return magic

    for alias, kernel_name in ALIASES.items():
        ip.register_magic_function(make_magic(kernel_name), magic_kind="cell", magic_name=alias)

    def side_kernel(line, cell):
        """%%side_kernel KERNEL_NAME: run this cell in any installed kernel."""
        run_in(line.strip(), cell)

    def side_kernels_stop(line):
        """Stop the helper kernels started by %%spark3 / %%client."""
        stop_all()

    ip.register_magic_function(side_kernel, magic_kind="cell", magic_name="side_kernel")
    ip.register_magic_function(side_kernels_stop, magic_kind="line", magic_name="side_kernels_stop")
