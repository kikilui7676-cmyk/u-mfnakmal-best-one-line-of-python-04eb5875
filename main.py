import os

LINE = "print('\\n'.join(''.join('#' if abs([(z:=0),*[z:=z*z+(c:=complex(x/30-2.1,y/13-1)) for _ in range(80)]][-1])<2 else ' ' for x in range(75)) for y in range(24)))"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/tmp"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

if __name__ == "__main__":
    main()
