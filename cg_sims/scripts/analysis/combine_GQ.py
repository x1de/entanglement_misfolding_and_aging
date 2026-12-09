# --- NOSCAR run record (start) ------------------------------------------------------------
# Added by NOSCAR; it changes nothing the script computes. Run as a program, it appends the
# command, times, versions, settings and sha256 checksums of the files Python itself opens
# (not those a compiled library opens itself, such as h5py's) to a .runlog named after it;
# a notebook prints them.
def _noscar_run_record(cell=False):
    import atexit
    import builtins
    import datetime
    import hashlib
    import os
    import stat
    import sys
    import uuid

    me = None if cell else globals().get("__file__")
    if not cell:  # only the program Python runs (python file.py, python -m), not a script
        caller = outer = sys._getframe(1)  # another program or a notebook runs (runpy, %run)
        while outer.f_back is not None:
            outer = outer.f_back
        by_m = outer is getattr(caller.f_back, "f_back", None)  # python -m: runpy, then it
        if not me or not (
            outer is caller or (by_m and outer.f_code.co_name == "_run_module_as_main")
        ):
            return None
    run, pid, here = uuid.uuid4().hex[:8], os.getpid(), os.getcwd()
    log = os.path.join(here, os.path.basename(me) + ".runlog") if me else None
    record = {"opened": {}, "dropped": 0, "busy": False, "log": log}
    records = getattr(sys, "_noscar_run_records", None)
    if records is None:
        records = sys._noscar_run_records = []
        skip = tuple(p for p in {sys.prefix, getattr(sys, "base_prefix", "")} if p)

        def note(event, args):
            if event != "open" or not records:
                return
            try:
                path = args[0]
                if isinstance(path, int):
                    return
                path = os.path.abspath(os.fsdecode(path))
                if path.endswith((".py", ".pyc")) or path.startswith(skip):
                    return
                for one in records:
                    if one["busy"] or path == one["log"] or path in one["opened"]:
                        continue
                    if len(one["opened"]) < 10000:
                        one["opened"][path] = None
                    else:
                        one["dropped"] += 1
            except Exception:
                pass

        if hasattr(sys, "addaudithook"):  # Python 3.8 or later
            # with globals of its own: holding the script's would keep its open files from
            # being written at exit (Python 3.8 clears hooks last)
            alone = {"__builtins__": builtins}
            sys.addaudithook(type(note)(note.__code__, alone, "note", None, note.__closure__))
    records[:] = [r for r in records if r["log"] != log]  # a notebook's first cell, run again
    records.append(record)

    def one_line(value, size=200):
        text = " ".join(str(value).split())
        return text if len(text) <= size else text[: size - 3] + "..."

    def write(text):
        try:
            if log is None:
                print("NOSCAR run record " + run + " " + one_line(text, 20000))
            else:
                with open(log, "a", encoding="utf-8") as fh:
                    fh.write(run + " " + one_line(text, 20000) + "\n")
        except Exception:
            pass

    def now():
        return datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat()

    def summary(value):  # a number or short text as it is; anything else by its type and size
        kind = type(value).__name__
        if type(value) in (bool, int, float, type(None)) or (
            type(value) in (str, bytes) and len(value) <= 60
        ):
            return repr(value)
        shape = getattr(value, "shape", None)
        if isinstance(shape, tuple):
            return "%s of shape %r" % (kind, shape)
        try:
            return "%s of length %d" % (kind, len(value))
        except Exception:
            return kind

    done = set()

    def checksum(path):
        try:
            info = os.stat(path)
            if path in done or not stat.S_ISREG(info.st_mode):  # a pipe would never end
                return
            done.add(path)
            digest = hashlib.sha256()
            with open(path, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 20), b""):
                    digest.update(chunk)
            size, mtime = info.st_size, info.st_mtime_ns
            write("sha256 %s %d %d %s" % (digest.hexdigest(), size, mtime, one_line(path, 4000)))
        except Exception:
            pass

    named = []  # what the command line names, from the folder the run starts in
    for arg in sys.argv[1:] if not cell else []:
        named += [os.path.abspath(n) for n in {arg, arg.split("=", 1)[-1]} if n]
    write("start " + now())
    write("command " + str(list(sys.argv)))
    write("python " + one_line(sys.version) + " at " + str(sys.executable))
    if me:
        record["busy"] = True
        checksum(os.path.abspath(me))
        record["busy"] = False

    def finish():
        if os.getpid() != pid or record not in records:  # a forked child, or finished already
            return
        record["busy"] = True
        try:
            opened = list(record["opened"])
            for path in named + opened[:500]:
                checksum(path)
            left = max(len(opened) - 500, 0) + record["dropped"]
            if left:
                write("unchecked %d more files opened, not checksummed" % left)
        except Exception:
            pass
        try:
            found = []
            for name, module in sorted(sys.modules.items()):
                version = getattr(module, "__version__", None)
                if "." not in name and not name.startswith("_") and isinstance(version, str):
                    found.append(name + " " + one_line(version, 40))
            write("versions " + (", ".join(found) or "(no package reported one)"))
        except Exception:
            pass
        try:
            names = sorted(vars(sys.modules["__main__"]).items(), key=lambda kv: kv[0])
        except Exception:
            names = []
        count = 0
        for name, value in names:
            if name.startswith("_") or name in ("In", "Out", "exit", "quit"):
                continue
            if callable(value) or isinstance(value, type(sys)):
                continue
            if count == 200:
                write("setting (more variables not recorded)")
                break
            try:
                write("setting " + name + " = " + one_line(summary(value)))
            except Exception:
                pass
            count += 1
        write("stop " + now())
        records.remove(record)

    if not cell:
        atexit.register(finish)
    return finish

if __name__ == "__main__":  # not when imported, nor in a multiprocessing worker
    try:
        _noscar_run_record()
    except Exception:
        pass
# --- NOSCAR run record (end) ---

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

QG_all = []
skip_index = [-1]
for i in range(50):
    if i in skip_index:
        continue
    else:
        QG = np.zeros((19999, 2))
        Q = np.loadtxt(f'../{i}/GQ/Q/{i}.Q', skiprows=1, delimiter=',')
        G = np.loadtxt(f'../{i}/GQ/G/{i}.G', skiprows=1, delimiter=',')
        
        # Add this check:
        if Q.shape[0] != 19999:
            print(f"Warning: Q file for traj {i} has {Q.shape[0]} lines (expected 19999)")
        else:
            print(f"traj {i}: Q OK")
        if G.shape[0] != 19999:
            print(f"Warning: G file for traj {i} has {G.shape[0]} lines (expected 19999)")
        else:
            print(f"traj {i}: G OK")
        
        fQ = Q[:,-1]
        fG = G[:,-1]

        QG[:,0] = fQ
        QG[:,1] = fG
        QG_all.append(QG)
        
QG_all = np.asarray(QG_all)
np.save('QG.npy',QG_all)

# Plot Free energy landscape on Q order parameter to see if the simulations reached the folded state.
raw_data_all = np.concatenate(QG_all, axis=0)
# Check if the simulations reached the folded state by plot Free energy landscape on Q order parameter.
x = raw_data_all[:, 0]
# Compute histogram
hist, bin_edges = np.histogram(x, bins=75, density=True)

# Avoid log(0) by masking or replacing zero probabilities
hist = np.where(hist == 0, np.nan, hist)  # or use a small epsilon instead

# Convert to free energy
F = -np.log(hist)
F -= np.nanmin(F)  # Optional: shift minimum to zero for better visualization

# Bin centers for plotting
bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])

# Plot
plt.figure(figsize=(8, 5))
plt.plot(bin_centers, F, lw=2)
plt.xlabel('Reaction Coordinate (Q)')
plt.ylabel('Free Energy (kT)')
plt.title('New model')
plt.grid(True)
plt.tight_layout()
plt.savefig('Q_free_energy.png', dpi=300)
plt.show()


# Check the distribution of G
y = raw_data_all[:, 1]
# Compute histogram
hist, bin_edges = np.histogram(y, bins=75, density=True)

# Avoid log(0) by masking or replacing zero probabilities
hist = np.where(hist == 0, np.nan, hist)  # or use a small epsilon instead

# Convert to free energy
F = -np.log(hist)
F -= np.nanmin(F)  # Optional: shift minimum to zero for better visualization

# Bin centers for plotting
bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])

# Plot
plt.figure(figsize=(8, 5))
plt.plot(bin_centers, F, lw=2)
plt.xlabel('Reaction Coordinate (G)')
plt.ylabel('Free Energy (kT)')
plt.title('New model')
plt.grid(True)
plt.tight_layout()
plt.savefig('G_free_energy.png', dpi=300)
plt.show()
