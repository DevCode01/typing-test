#!/usr/bin/env python3
"""
typing-test — Terminal typing speed test.

Measures your typing speed (WPM) and accuracy with randomly selected words.
Pure Python, zero dependencies, ANSI-colored output.
"""

import random
import time
import sys
import os
from typing import List, Tuple

# ─── Word lists ──────────────────────────────────────────────────────────────

EASY_WORDS = [
    "cat", "dog", "run", "big", "red", "sun", "hat", "cup", "pen", "box",
    "fish", "bird", "tree", "star", "moon", "rain", "door", "book", "hand", "ball",
    "lamp", "fork", "bell", "nest", "wind", "rock", "ship", "cake", "rose", "duck",
    "frog", "drum", "flag", "kite", "lock", "milk", "coin", "bell", "tent", "desk",
]

MEDIUM_WORDS = [
    "python", "guitar", "planet", "window", "garden", "bridge", "candle", "desert",
    "forest", "silver", "castle", "dragon", "marble", "orange", "puzzle", "rabbit",
    "shield", "thunder", "violet", "winter", "anchor", "basket", "copper", "dagger",
    "engine", "flame", "goblet", "harbor", "insect", "jungle", "kitten", "lumber",
    "mirror", "nectar", "oxygen", "pepper", "quiver", "ribbon", "saddle", "temple",
    "umbrella", "village", "walnut", "zephyr", "blossom", "crystal", "dolphin",
]

HARD_WORDS = [
    "algorithm", "benevolent", "cathedral", "dictionary", "elaborate", "fascinate",
    "generator", "hierarchy", "influence", "jigsaw", "knowledge", "landscape",
    "magnificent", "notorious", "obstacle", "paradox", "quadrant", "redundant",
    "symphony", "turbulent", "ubiquitous", "validator", "wholesome", "xylophone",
    "yearning", "zeppelin", "anonymous", "benchmark", "cigarette", "dilemma",
    "enthusiasm", "fluctuate", "guerrilla", "hypnotize", "illuminate", "juxtapose",
    "legitimate", "metaphor", "negotiate", "obsession", "privilege", "questionnaire",
    "rhetorical", "silhouette", "threshold", "unanimous", "vocabulary", "warranty",
]

ALL_WORDS = EASY_WORDS + MEDIUM_WORDS + HARD_WORDS

# ─── ANSI helpers ────────────────────────────────────────────────────────────

def _c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m"

def green(text: str) -> str:
    return _c("32", text)

def red(text: str) -> str:
    return _c("31", text)

def yellow(text: str) -> str:
    return _c("33", text)

def cyan(text: str) -> str:
    return _c("36", text)

def bold(text: str) -> str:
    return _c("1", text)

def dim(text: str) -> str:
    return _c("2", text)

# ─── Core typing test ────────────────────────────────────────────────────────

def pick_words(difficulty: str, count: int) -> List[str]:
    """Pick `count` random words at the given difficulty."""
    pool = {"easy": EASY_WORDS, "medium": MEDIUM_WORDS, "hard": HARD_WORDS}.get(
        difficulty, ALL_WORDS
    )
    return random.sample(pool, min(count, len(pool)))


def run_round(words: List[str]) -> Tuple[float, float, int, int]:
    """
    Run one typing round.
    Returns (wpm, accuracy_pct, correct_count, total_typed).
    """
    correct = 0
    total_chars = 0
    total_typed_chars = 0
    start_time = time.time()

    for i, target in enumerate(words):
        # Show progress
        _clear_line()
        print(f"\r  {bold('Word')} {cyan(str(i + 1))}/{len(words)}  "
              f"{dim('─' if i > 0 else '')}", end="", flush=True)

        if i > 0:
            # Brief pause between words
            time.sleep(0.1)

        # Prompt
        print(f"\n\n    {bold('Type:')}  {yellow(target)}\n")
        sys.stdout.write(f"    {bold('>')} ")
        sys.stdout.flush()

        try:
            typed = input().strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        total_typed_chars += len(typed)
        total_chars += len(target)

        if typed == target:
            correct += 1
            print(f"    {green('✓ Correct!')}")
        else:
            # Show diff
            diff = _highlight_diff(target, typed)
            print(f"    {red('✗ Expected:')} {diff}")

    elapsed = time.time() - start_time
    minutes = elapsed / 60.0

    # WPM: (total chars / 5) / minutes, standard typing formula
    wpm = (total_chars / 5.0) / minutes if minutes > 0 else 0
    accuracy = (correct / len(words)) * 100 if words else 0

    return round(wpm, 1), round(accuracy, 1), correct, len(words)


def _highlight_diff(target: str, typed: str) -> str:
    """Show target word with wrong characters highlighted in red."""
    result = []
    for i, c in enumerate(target):
        if i < len(typed) and typed[i] == c:
            result.append(green(c))
        elif i < len(typed):
            result.append(red(c))
        else:
            result.append(red("_"))
    return "".join(result)


def _clear_line():
    """Clear the current line (carriage return + spaces)."""
    sys.stdout.write("\033[K")


# ─── Display helpers ─────────────────────────────────────────────────────────

def show_title():
    """Show the game title banner."""
    print()
    print(f"  {bold('╔══════════════════════════╗')}")
    print(f"  {bold('║')}   {cyan('⌨  TYPING TEST  ⌨')}   {bold('║')}")
    print(f"  {bold('╚══════════════════════════╝')}")
    print()


def show_stats(wpm: float, accuracy: float, correct: int, total: int):
    """Show final stats in a nice box."""
    print()
    print(f"  {bold('╔══════════════════════════╗')}")
    print(f"  {bold('║')}      {bold('RESULTS')}          {bold('║')}")
    print(f"  {bold('╠══════════════════════════╣')}")

    wpm_str = green(str(wpm)) if wpm >= 40 else (yellow(str(wpm)) if wpm >= 20 else red(str(wpm)))
    acc_str = green(f"{accuracy}%") if accuracy >= 90 else (yellow(f"{accuracy}%") if accuracy >= 70 else red(f"{accuracy}%"))

    print(f"  {bold('║')}  Speed:  {wpm_str:>12} WPM  {bold('║')}")
    print(f"  {bold('║')}  Accuracy: {acc_str:>11}    {bold('║')}")
    print(f"  {bold('║')}  Words:  {green(str(correct))}/{total:>5}         {bold('║')}")
    print(f"  {bold('╚══════════════════════════╝')}")

    # Rating
    if wpm >= 60 and accuracy >= 95:
        rating = green("🏆 Outstanding! You're a typing master!")
    elif wpm >= 40 and accuracy >= 90:
        rating = cyan("🌟 Great job! Very fast and accurate.")
    elif wpm >= 30 and accuracy >= 80:
        rating = yellow("👍 Good! A bit more practice and you'll be fast.")
    elif wpm >= 20:
        rating = yellow("📈 Not bad! Keep practicing to improve.")
    else:
        rating = red("🐢 Try again — practice makes perfect!")
    print(f"\n  {rating}")
    print()


def show_menu() -> Tuple[str, int]:
    """Show difficulty menu, return (difficulty, word_count)."""
    while True:
        show_title()
        print(f"  {bold('Select difficulty:')}")
        print(f"    {cyan('1')}  Easy   ({len(EASY_WORDS)} words)")
        print(f"    {cyan('2')}  Medium ({len(MEDIUM_WORDS)} words)")
        print(f"    {cyan('3')}  Hard   ({len(HARD_WORDS)} words)")
        print(f"    {cyan('4')}  Mixed  (all words)")
        print(f"    {cyan('q')}  Quit")
        print()
        sys.stdout.write(f"  {bold('Choose')} [1-4/q]: ")
        sys.stdout.flush()

        choice = input().strip().lower()

        diff_map = {"1": "easy", "2": "medium", "3": "hard", "4": "mixed"}
        if choice in diff_map:
            difficulty = diff_map[choice]
            break
        elif choice == "q":
            return ("quit", 0)
        print(f"\n  {red('Invalid choice. Try again.')}")
        time.sleep(1)
        _clear_screen()

    # Word count
    while True:
        print()
        sys.stdout.write(f"  {bold('Number of words')} [5-50, default=10]: ")
        sys.stdout.flush()
        inp = input().strip()
        if inp == "":
            return (difficulty, 10)
        try:
            n = int(inp)
            if 5 <= n <= 50:
                return (difficulty, n)
        except ValueError:
            pass
        print(f"  {red('Enter a number between 5 and 50.')}")


def _clear_screen():
    """Clear terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")


# ─── Main ────────────────────────────────────────────────────────────────────

def main():
    try:
        while True:
            _clear_screen()
            difficulty, word_count = show_menu()
            if difficulty == "quit":
                print(f"\n  {cyan('Goodbye!')} 👋\n")
                break

            _clear_screen()
            show_title()
            words = pick_words(difficulty, word_count)

            print(f"  Difficulty: {bold(difficulty.capitalize())}  |  "
                  f"Words: {bold(str(word_count))}")
            print(f"  {dim('Type each word exactly as shown and press Enter.')}")
            print(f"  {dim('Press Ctrl+C anytime to quit.')}\n")
            print(f"  {bold('Get ready...')}", end="", flush=True)
            time.sleep(1.5)
            print(f"  {green('Go!')}\n")

            wpm, accuracy, correct, total = run_round(words)
            show_stats(wpm, accuracy, correct, total)

            print(f"\n  {dim('Press Enter to play again, or type')} "
                  f"{red('q')}{dim(' to quit')}... ", end="")
            again = input().strip().lower()
            if again == "q":
                print(f"\n  {cyan('Goodbye!')} 👋\n")
                break

    except KeyboardInterrupt:
        print(f"\n\n  {cyan('Goodbye!')} 👋\n")
    except EOFError:
        print()


if __name__ == "__main__":
    main()
