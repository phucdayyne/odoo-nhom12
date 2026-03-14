import subprocess
with open("gitlog2.txt", "w", encoding="utf-8") as f:
    f.write(subprocess.check_output("git log --oneline -n 10", shell=True).decode("utf-8", errors="ignore"))
