#!/usr/bin/env python3

import argparse
import os
import sys

from converter.config import DEFAULT_INPUT, DEFAULT_OUTPUT
from converter.utils import get_device
from converter.depth import load_depth_model
from converter.processor import process_video

def main():
    parser = argparse.ArgumentParser(
        description="Convert a normal 2D video into red/cyan anaglyph 3D using Depth Anything V2."
    )

    parser.add_argument("--input", default=DEFAULT_INPUT, help="Input video")
    parser.add_argument("--output", default=DEFAULT_OUTPUT, help="Output video")

    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"ERROR: Input video not found: {args.input}")
        sys.exit(1)

    device = get_device()

    print("\n==============================")
    print("  2D -> Anaglyph 3D Converter")
    print("==============================\n")

    print(f"Input  : {args.input}")
    print(f"Output : {args.output}")
    print(f"Device : {device}\n")

    depth_pipe = load_depth_model(device)
    process_video(args.input, args.output, depth_pipe)

if __name__ == "__main__":
    main()