#!/usr/bin/env python3
"""stats - Basic statistics calculator. Zero deps."""
import sys, math

def calc(numbers):
    n = sorted(numbers)
    count = len(n)
    total = sum(n)
    mean = total / count
    variance = sum((x - mean)**2 for x in n) / count
    std = math.sqrt(variance)
    median = n[count//2] if count % 2 else (n[count//2-1] + n[count//2]) / 2
    q1 = n[count//4] if count >= 4 else n[0]
    q3 = n[3*count//4] if count >= 4 else n[-1]
    print(f"Count:    {count}")
    print(f"Sum:      {total:.4f}")
    print(f"Mean:     {mean:.4f}")
    print(f"Median:   {median:.4f}")
    print(f"Std Dev:  {std:.4f}")
    print(f"Variance: {variance:.4f}")
    print(f"Min:      {n[0]:.4f}")
    print(f"Max:      {n[-1]:.4f}")
    print(f"Range:    {n[-1]-n[0]:.4f}")
    print(f"Q1:       {q1:.4f}")
    print(f"Q3:       {q3:.4f}")
    print(f"IQR:      {q3-q1:.4f}")

def main():
    if len(sys.argv) > 1:
        numbers = [float(x) for x in sys.argv[1:]]
    else:
        numbers = [float(line.strip()) for line in sys.stdin if line.strip()]
    if not numbers: print("No data"); sys.exit(1)
    calc(numbers)

if __name__ == "__main__":
    main()
