#!/usr/bin/env python3
"""exp0_env_probe.py -- record exactly what thermal/energy instrumentation this
machine exposes. Measured answer to "do you have access to equipment that can
measure heat on actual hardware?"

Writes results/exp0_env_probe.json
"""
import json, os, glob, platform, shutil, subprocess, sys, datetime

def read(p):
    try:
        with open(p) as f:
            return f.read().strip()
    except Exception:
        return None

probe = {
    "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "platform": platform.platform(),
    "python": sys.version.split()[0],
}

# CPU
cpuinfo = read("/proc/cpuinfo") or ""
model = next((l.split(":",1)[1].strip() for l in cpuinfo.splitlines() if l.startswith("model name")), None)
mhz = [l.split(":",1)[1].strip() for l in cpuinfo.splitlines() if l.startswith("cpu MHz")]
probe["cpu"] = {"model": model, "logical_cpus": os.cpu_count(), "cpu_mhz_samples": mhz[:8]}

# thermal interfaces
probe["interfaces"] = {
    "thermal_zones": sorted(glob.glob("/sys/class/thermal/thermal_zone*")),
    "hwmon": sorted(glob.glob("/sys/class/hwmon/hwmon*")),
    "powercap_rapl": sorted(glob.glob("/sys/class/powercap/**", recursive=True)),
    "sensors_cli": bool(shutil.which("sensors")),
    "perf_cli": bool(shutil.which("perf")),
    "turbostat_cli": bool(shutil.which("turbostat")),
}
# container detection
cg = read("/proc/1/cgroup") or ""
probe["containerized"] = ("docker" in cg) or ("kubepods" in cg) or ("containerd" in cg) or os.path.exists("/.dockerenv")

# what a bare-metal machine would expose (for the reply / repro docs)
probe["expected_on_bare_metal"] = {
    "linux_temp": "/sys/class/thermal/thermal_zone*/temp or /sys/class/hwmon/hwmon*/temp*_input via lm-sensors (coretemp/k10temp)",
    "linux_energy": "/sys/class/powercap/intel-rapl:*/energy_uj (RAPL, microjoules); perf stat -e power/energy-pkg/",
    "windows": "HWiNFO / LibreHardwareMonitor (temp + package power), Intel Power Gadget",
    "macos": "powermetrics --samplers smc,cpu_power (temp + power), needs sudo",
}
probe["verdict"] = (
    "No thermal or energy counters are exposed in this environment"
    if not (probe["interfaces"]["thermal_zones"] or probe["interfaces"]["hwmon"] or probe["interfaces"]["powercap_rapl"])
    else "Some thermal/energy interfaces present; see lists"
)

os.makedirs("results", exist_ok=True)
with open("results/exp0_env_probe.json", "w") as f:
    json.dump(probe, f, indent=2)
print(json.dumps(probe, indent=2))
