import cv2
import numpy as np

from converter.config import STEREO_STRENGTH, MAX_DISPLACEMENT

def create_stereo_pair(frame, depth):
    """
    Create left and right eye images using depth-based horizontal
    pixel displacement.
    """
    height, width = frame.shape[:2]

    x, y = np.meshgrid(
        np.arange(width, dtype=np.float32),
        np.arange(height, dtype=np.float32)
    )

    disparity = depth * STEREO_STRENGTH * width
    disparity = np.clip(disparity, 0, MAX_DISPLACEMENT)

    left_x = x - disparity
    right_x = x + disparity

    left_eye = cv2.remap(
        frame,
        left_x,
        y,
        interpolation=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REFLECT
    )

    right_eye = cv2.remap(
        frame,
        right_x,
        y,
        interpolation=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REFLECT
    )

    return left_eye, right_eye

def create_anaglyph(left_eye, right_eye):
    """
    Standard red/cyan anaglyph.
    """
    output = np.zeros_like(left_eye)

    # Cyan = right eye
    output[:, :, 0] = right_eye[:, :, 0]
    output[:, :, 1] = right_eye[:, :, 1]

    # Red = left eye
    output[:, :, 2] = left_eye[:, :, 2]

    return output
