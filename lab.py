"""03 · Capturing the residual stream with hooks"""
import json


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def lab03(rng):
    """Capture each site of a small residual block."""
    x = [1, 0]
    mid = add(x, [.5, 1])
    write = [0, 2*max(mid[0]-1, 0)]
    # TODO post · See README.md for the exercise.
    return dict(pre=x, mid=mid, mlp=write, post=todo("post"))


if __name__ == "__main__":
    result = lab03(None)
    print(json.dumps(result, indent=2, allow_nan=False))
