#!/usr/bin/env python3
"""Typing speed test — measure WPM and accuracy."""

import random
import time

WORDS = ["cat", "dog", "sun", "python", "planet", "algorithm", "benevolent"]

def pick_words(count):
    return random.sample(WORDS, min(count, len(WORDS)))

def run_test(words):
    correct = 0
    start = time.time()
    for target in words:
        print(f"\nType: {target}")
        typed = input("> ").strip()
        if typed == target:
            correct += 1
            print("✓ Correct!")
        else:
            print(f"✗ Expected: {target}")
    elapsed = time.time() - start
    wpm = (sum(len(w) for w in words) / 5) / (elapsed / 60)
    acc = (correct / len(words)) * 100
    return wpm, acc, correct, len(words)

def main():
    words = pick_words(5)
    wpm, acc, c, t = run_test(words)
    print(f"\nWPM: {wpm:.1f} | Accuracy: {acc:.1f}% | {c}/{t} correct")

if __name__ == "__main__":
    main()
