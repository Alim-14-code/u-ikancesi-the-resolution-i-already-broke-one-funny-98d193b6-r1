#!/usr/bin/env python3
import os
import sys

def main():
    entry = "My resolution was no screens before bed; last night I researched sleep hygiene until 2 a.m. and bookmarked the sunrise."
    
    if not (1 <= len(entry) <= 160):
        print(f"Entry length {len(entry)} out of bounds (1-160)", file=sys.stderr)
        sys.exit(1)
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_file = os.environ.get("OUTPUT", os.path.join(output_dir, "entry.txt"))
    
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    with open(output_file, "w") as f:
        f.write(entry)
    
    print(f"Wrote {len(entry)} characters to {output_file}")

if __name__ == "__main__":
    main()