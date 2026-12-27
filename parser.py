import shlex

def parse(path):
    config = {}
    section = None
    entry = None
    with open(path) as f:
        for raw in f:
            words = shlex.split(raw)      # splits words and handles "quotes"
            if not words:
                continue                  # skip empty lines
            cmd = words[0]
            if cmd == "config":
                section = " ".join(words[1:])
                config[section] = {}
            elif cmd == "edit":
                entry = words[1]
                config[section][entry] = {}
            elif cmd == "set":
                key = words[1]
                values = words[2:]
                config[section][entry][key] = values
            elif cmd == "next":
                entry = None
            elif cmd == "end":
                section = None
    return config

if __name__ == "__main__":
    print(parse("sample.conf"))