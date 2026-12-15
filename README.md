# Room Mode Spacing Audit

Calculate the axial resonance frequencies of a rectangular room and find neighboring modes that cluster together.

![Sample run from Room Mode Spacing Audit](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Enter room dimensions in meters, a frequency ceiling, and a threshold for neighboring modes. The calculation models axial modes along the three dimensions using a sound speed of 343 m/s. The report includes frequencies and their spacings with acoustic treatment and other room effects outside this model.

Set min_hz to focus on a band, such as 40–120 Hz. Both frequency limits are inclusive, and the spacing report compares modes in that band. Set sound_speed_m_s to a value from 300 through 400 to use a different air sound speed. The default is 343 m/s.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check exercises the bundled scenario and boundary cases through the command-line interface.
