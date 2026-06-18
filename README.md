# ⌨️ Typing Test

A **terminal-based typing speed test** built with pure Python. Measure your typing speed (WPM), accuracy, and track your progress across multiple difficulty levels.

![Screenshot](preview.png)

## Features

- 🎯 **Three difficulty levels** — Easy (common short words), Medium, and Hard (longer/more complex words)
- 🔀 **Mixed mode** — random words from all difficulty pools
- ⏱️ **Real-time WPM tracking** — standard typing formula (5 chars = 1 word)
- ✅ **Per-word feedback** — green for correct, red highlighting for mistakes
- 📊 **Detailed results** — WPM, accuracy percentage, words correct/total
- 🏆 **Performance rating** — personalized feedback based on your score
- 🎨 **Colorful ANSI terminal UI** — clean, easy-to-read interface
- 🔧 **Zero dependencies** — pure Python 3, stdlib only

## Installation

```bash
# Clone the repo
git clone https://github.com/DevCode01/typing-test.git
cd typing-test

# Run it (no install needed)
python3 typing_test.py
```

## Usage

1. Run `python3 typing_test.py`
2. Select a difficulty level (1–4)
3. Choose how many words to type (5–50, default 10)
4. Type each word exactly as shown and press **Enter**
5. Get your results with WPM, accuracy, and a performance rating

```
╔══════════════════════════╗
║   ⌨  TYPING TEST  ⌨     ║
╚══════════════════════════╝

  Type:  algorithm

  > algorithm
  ✓ Correct!

  Type:  benevolent

  > benevolen
  ✗ Expected: benevolen
```

### Difficulty Levels

| Level | Word Pool | Example Words |
|-------|-----------|--------------|
| Easy | 40 words | cat, dog, sun, tree, book |
| Medium | 50 words | python, guitar, planet, garden |
| Hard | 48 words | algorithm, benevolent, magnificent |
| Mixed | All 138+ words | Random from all pools |

### Scoring

- **WPM** (Words Per Minute) = (total characters typed / 5) / minutes elapsed
- **Accuracy** = (words correct / total words) × 100%
- **Rating**: 🏆 60+ WPM & 95%+ accuracy → Outstanding!

## Requirements

- Python 3.6+
- A terminal that supports ANSI escape codes (Linux, macOS, Windows Terminal)

## Why this exists

A clean, distraction-free typing test that runs entirely in your terminal — no browser needed, no ads, no tracking. Just you and your keyboard.

---

*Built with Python and ANSI escape codes. No frameworks, no dependencies.*
