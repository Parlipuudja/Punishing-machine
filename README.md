# Ihunuhtleja

*This README.md file is 95% Claude-generated, with human-made adjustments and "What I learned" section*

A LEGO-based robotic "discipline machine" powered by Raspberry Pi — a satirical high school robotics project inspired by a history teacher's quip about reintroducing classroom discipline.

## Demo

- [IMG_2483.MOV](IMG_2483.MOV) — video demonstration
- [Trello Ihunuhtleja.png](Trello%20Ihunuhtleja.png) — project management board

## Motivation

Born from a humorous quote by history teacher Indrek Riigor, this project tackles the "problem" of classroom discipline through robotics. The result: a LEGO house that conceals a servo-driven "punishing" striking mechanism, combining engineering with satire.

## Features

- **Servo-controlled striking mechanism** — GPIO-driven angular servo with calibrated pulse widths
- **LEGO gear transmission** — mechanical force/speed conversion through gear trains
- **Decorative LEGO enclosure** — the mechanism hides inside a LEGO house facade
- **4 design iterations** — evolved from paper sketch to integrated Raspberry Pi system

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3 |
| Hardware | Raspberry Pi 4 |
| GPIO Control | gpiozero (AngularServo) |
| Construction | LEGO bricks, gears, servo motors |
| Dependencies | gpiozero, time (standard library) |

## Getting Started

```bash
python3 ihunuhtleja.py
```

Requires a Raspberry Pi with a servo connected to GPIO pin 23.

## Project Structure

```
├── ihunuhtleja.py                      # Servo control script (6 lines)
├── ihunuhtleja.pdf                     # Main project documentation (13 pages)
├── Ihunuhtleja-projekti haldus.pdf     # Project management document
├── Trello Ihunuhtleja.png              # Trello board screenshot
├── IMG_2483.MOV                        # Video demonstration
└── *.docx                              # Additional documentation
```

## What I Learned

- **How to build a project on Raspberry Pi** — I wasn't very good at getting the code and hardware to work together, I will admit.

- **Computers can be a lot of fun - especially on funny projects!** — Working with the same friends as in the previous Labyrinth project, it was perhaps the most light-hearted project I had ever done. Fond memories, indeed.

## Team

Marie Aamisepp, Hendrik Pärli, Reti Reinik, Sigrid Siinmaa
