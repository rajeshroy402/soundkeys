# Soundkeys – Keyboard Soundboard

This repository contains the source code and assets for **soundkeys**, a simple
keyboard soundboard written in Python.  Soundkeys plays a short sound every
time you press a key and supports multiple sound profiles:

- **gun** – bursts of noise resembling gunshots
- **cat** – sine‑wave sweeps reminiscent of a meow
- **dog** – low‑frequency pulses mimicking barking
- **mix** – randomly chooses from all available sounds

By default, five placeholder `.wav` files are provided for each profile.  You
can regenerate or replace these with your own sound effects.

## Requirements

- Python 3 (tested with 3.8+)
- [`pygame`](https://www.pygame.org/) for audio playback (`python3-pygame` package on Debian/Ubuntu)
- [`pynput`](https://pynput.readthedocs.io/) for global key listening (`python3-pynput` package on Debian/Ubuntu)

Install the dependencies on Debian or Ubuntu with:

```bash
sudo apt update
sudo apt install python3 python3-pygame python3-pynput
```

Alternatively, you can install them via pip:

```bash
pip3 install pygame pynput
```

## Running

1. Clone or download this repository.
2. (Optional) Regenerate the placeholder sounds: `python3 generate_sounds.py`.  This will
   write new `.wav` files into the `sounds/` directory.
3. Run the soundboard:

   ```bash
   python3 soundkeys --profile mix
   ```

   Use the following function keys to switch profiles on the fly:
   - **F5** – Cat profile
   - **F6** – Dog profile
   - **F7** – Gun profile
   - **F8** – Mix (random)
   Press **Esc** to quit.

## Customising

The sound files live in `sounds/<profile>/`.  Feel free to replace them with
your own `.wav` files (keeping the same directory structure).  The program will
load every `.wav` file in each profile directory and choose randomly when
playing sounds.  Make sure the files are short (less than a second) to avoid
overlap.

## Packaging as a .deb

If you’d like to build a Debian package, a minimal packaging structure is
included under `debian/`.  To build the `.deb`:

```bash
dpkg-deb --build debian soundkeys.deb
```

Replace the `Version` and `Depends` fields as appropriate.  See the `control`
file for more details.

## License

The placeholder sound generation code and this repository are released under
the MIT License.  The placeholder sound files themselves are synthesized and
free to use without attribution.  If you download and replace them with
third‑party sounds, make sure you follow the licensing terms of those files.