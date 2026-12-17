"""03 · Capturing the residual stream with hooks"""
import json


def add(a, b, scale=1.):
    return [x + scale*y for x, y in zip(a, b, strict=True)]


def lab03(rng):
    """Capture each site of a small residual block."""
    x = [1, 0]
    mid = add(x, [.5, 1])
    write = [0, 2*max(mid[0]-1, 0)]
    return dict(pre=x, mid=mid, mlp=write, post=add(mid, write))


if __name__ == "__main__":
    result = lab03(None)
    print(json.dumps(result, indent=2, allow_nan=False))
