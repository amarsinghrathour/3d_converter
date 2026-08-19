import time
import cv2
import numpy as np
from PIL import Image
from tqdm import tqdm

from converter.config import TEMPORAL_SMOOTHING
from converter.depth import normalize_depth, resize_depth
from converter.stereo import create_stereo_pair, create_anaglyph

def process_video(input_path, output_path, depth_pipe):
    cap = cv2.VideoCapture(input_path)

    if not cap.isOpened():
        raise RuntimeError(f"Unable to open video: {input_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30.0

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    print("Input video")
    print("-----------")
    print(f"Resolution : {width}x{height}")
    print(f"FPS        : {fps:.2f}")
    print(f"Frames     : {frame_count}\n")

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    writer = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    if not writer.isOpened():
        raise RuntimeError("Unable to create output video")

    start_time = time.time()
    progress = tqdm(total=frame_count, unit="frame", desc="Converting")

    frame_number = 0
    previous_depth = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_number += 1

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(rgb)

        result = depth_pipe(pil_image)
        depth_image = result["depth"]
        depth = np.array(depth_image).astype(np.float32)

        depth = normalize_depth(depth)
        depth = resize_depth(depth, width, height)

        if previous_depth is not None:
            depth = (TEMPORAL_SMOOTHING * previous_depth) + ((1.0 - TEMPORAL_SMOOTHING) * depth)

        previous_depth = depth

        left_eye, right_eye = create_stereo_pair(frame, depth)
        anaglyph = create_anaglyph(left_eye, right_eye)

        writer.write(anaglyph)
        progress.update(1)

    progress.close()
    cap.release()
    writer.release()

    elapsed = time.time() - start_time

    print("\nFinished")
    print("--------")
    print(f"Output : {output_path}")
    print(f"Time   : {elapsed / 60:.1f} minutes")
