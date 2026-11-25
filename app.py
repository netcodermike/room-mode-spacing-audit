from math import floor, isfinite


def number(data, key, low, high):
    value = data[key]
    if type(value) not in (int, float) or not isfinite(value) or not low <= value <= high:
        raise ValueError(f"{key} must be a number from {low} through {high}")
    return value


def analyze(data):
    ceiling = number(data, "max_hz", 1, 1000)
    threshold = number(data, "spacing_hz", 0, 1000)
    modes = []
    for axis in ("length", "width", "height"):
        dimension = number(data, axis + "_m", 0.1, 80)
        fundamental = 343 / (2 * dimension)
        for order in range(1, floor(ceiling / fundamental) + 1):
            modes.append((fundamental * order, axis, order))
    modes.sort()
    neighbors = [(second[0] - first[0], first, second) for first, second in zip(modes, modes[1:])]

    def render(mode):
        hz, axis, order = mode
        return {"hz": round(hz, 3), "axis": axis, "order": order}

    close = [{"spacing_hz": round(gap, 3), "modes": [render(first), render(second)]}
             for gap, first, second in neighbors if gap <= threshold]
    return {"mode_count": len(modes), "close_pair_count": len(close),
            "closest_spacing_hz": round(min(gap for gap, _, _ in neighbors), 3) if neighbors else None,
            "modes": list(map(render, modes)), "close_pairs": close}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
