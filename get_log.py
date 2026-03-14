import os
import subprocess
try:
    out = subprocess.check_output("git log -n 10 --oneline", shell=True)
    with open("gitlog.txt", "wb") as f:
        f.write(out)
except Exception as e:
    with open("gitlog.txt", "w") as f:
        f.write(str(e))
