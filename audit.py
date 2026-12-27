with open("sample.conf") as f:
    for number, line in enumerate(f, start=1):
        line = line.strip()
        if line.startswith("set allowaccess"):
            services = line.split()[2:]
            for bad in ["telnet", "http"]:
                if bad in services:
                    print(f"[HIGH] Line {number}: insecure admin protocol '{bad}' enabled")