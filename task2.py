import json
import time
from hyperloglog import HyperLogLog
file_path = "lms-stage-access.log"

def load_ips(file_path):
    ips = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            try:
                data = json.loads(line)
                ip = data.get("remote_addr")
                if ip:
                    ips.append(ip)
            except:
                continue
    return ips

def exact_count(ips):
    start = time.time()
    unique_ips = set(ips)
    elapsed = time.time() - start
    return len(unique_ips), elapsed

def hll_count(ips):
    start = time.time()
    hll = HyperLogLog(0.01)
    for ip in ips:
        hll.add(ip)
    elapsed = time.time() - start
    return len(hll), elapsed

if __name__ == "__main__":
    file_path = "lms-stage-access.log"

    ips = load_ips(file_path)

    exact_val, exact_time = exact_count(ips)

    hll_val, hll_time = hll_count(ips)

    print("Результати порівняння:")
    print("                       Точний підрахунок   HyperLogLog")
    print(f"Унікальні елементи              {exact_val:.1f}      {hll_val:.1f}")
    print(f"Час виконання (сек.)            {exact_time:.2f}          {hll_time:.2f}")
