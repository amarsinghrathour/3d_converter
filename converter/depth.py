import cv2
import numpy as np
from transformers import pipeline

from converter.config import DEPTH_BLUR_SIZE

def normalize_depth(depth):
    """
    Convert arbitrary depth output to 0..1.
    """
    depth = np.asarray(depth).astype(np.float32)

    min_value = np.percentile(depth, 2)
    max_value = np.percentile(depth, 98)

    depth = (depth - min_value) / (max_value - min_value + 1e-8)
    depth = np.clip(depth, 0.0, 1.0)

    return depth

def resize_depth(depth, width, height):
    depth = cv2.resize(
        depth,
        (width, height),
        interpolation=cv2.INTER_CUBIC
    )

    if DEPTH_BLUR_SIZE > 1:
        depth = cv2.GaussianBlur(
            depth,
            (DEPTH_BLUR_SIZE, DEPTH_BLUR_SIZE),
            0
        )

    return depth

def load_depth_model(device):
    print("\nLoading Depth Anything V2...")
    print(f"Device: {device}\n")

    model_name = "depth-anything/Depth-Anything-V2-Small-hf"
    depth_pipe = pipeline(
        task="depth-estimation",
        model=model_name,
        device=device
    )

    return depth_pipe
