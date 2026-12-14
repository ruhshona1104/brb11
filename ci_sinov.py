import subprocess
import yaml
 
fayl = ".github/workflows/test.yml"
qadamlar = yaml.safe_load(open(fayl))["jobs"]["test"]["steps"]
 
holat = "YASHIL"
for q in qadamlar:
    if "run" in q:
        r = subprocess.run(q["run"], shell=True,
                           capture_output=True)
        if r.returncode == 0:
            print("OK   -", q["run"])
        else:
            print("XATO -", q["run"])
            holat = "QIZIL"
            break
print("Natija:", holat)
