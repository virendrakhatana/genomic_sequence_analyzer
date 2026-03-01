import sys
from collections import Counter

def analyze(s):
    s = s.upper().strip()

    if not s:
        print("No DNA sequence was provided.")
        return

    allowed = {"A", "T", "G", "C"}
    if not set(s).issubset(allowed):
        print("Invalid input: only A, T, G, and C are allowed.")
        return

    counts = Counter(s)
    total = len(s)
    gc = ((counts["G"] + counts["C"]) / total) * 100
    at = ((counts["A"] + counts["T"]) / total) * 100

    print("\nDNA Analysis Report")
    print("=" * 30)
    print(f"Sequence length : {total} bases")
    print(f"A : {counts['A']}")
    print(f"T : {counts['T']}")
    print(f"G : {counts['G']}")
    print(f"C : {counts['C']}")
    print(f"GC% : {round(gc, 2)}%")
    print(f"AT% : {round(at, 2)}%")
    print("=" * 30)

if __name__ == "__main__":
    seq = sys.argv[1] if len(sys.argv) > 1 else input("Enter DNA sequence: ")
    analyze(seq)
    