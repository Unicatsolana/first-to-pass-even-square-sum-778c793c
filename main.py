import os

def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    names.sort()
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    total = 0
    # Parity is decided by the final digit byte; only even tokens need
    # exact big-integer parsing (up to 1000 digits) before squaring.
    for tok in data.split():
        if tok[-1] in b"02468":
            v = int(tok)
            total += v * v
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as f:
        f.write(str(total).encode())
        f.write(b"\n")

if __name__ == "__main__":
    main()
