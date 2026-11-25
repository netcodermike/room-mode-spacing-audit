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

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.
