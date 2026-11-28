# Smart Handheld Vein Visualization
## Overview
Experimental near-infrared imaging concept with a real-time computer vision pipeline. This reconstructed implementation highlights candidate dark branching structures on synthetic targets, not clinically suitable veins.
## Architecture
```mermaid
flowchart LR
 A[Camera] --> B[Quality gate]
 B --> C[CLAHE and multiscale morphology]
 C --> D[Segmentation mask]
 D --> E[Overlay and latency display]
```
## Modules
| File | Responsibility |
|---|---|
| src/vision.py | Contrast enhancement, multiscale black-hat segmentation, overlay |
| src/quality.py | Brightness and blur checks |
| src/live.py | Capture, quality gate, display and latency |
| src/model.py | Optional ONNX inference adapter |
| tools/synthetic_target.py | Reproducible non-human target |
| tests/test_vision.py | Shape and quality assertions |
## Setup
Python 3.10+, USB camera. Run python -m pip install -r requirements.txt, then python src/live.py --camera 0. Press q to exit. Generate a target with python tools/synthetic_target.py. Run python -m unittest discover -s tests.
## Algorithm
Grayscale conversion and Gaussian smoothing precede CLAHE. Black-hat morphology at three scales enhances dark features; Otsu thresholding and morphological opening form a binary mask. A brightness and Laplacian-variance gate suppresses poor frames. The live interface reports processing latency, not measured end-to-end FPS.
## AI extension
The optional ONNX adapter accepts grayscale 256x256 input and single-channel logits. It is not wired into the live baseline; compatible trained weights and validation are not supplied.
## Validation and limitations
See [validation](docs/VALIDATION.md). No clinical use, patient selection or needle guidance. Camera spectral response and illumination safety require separate assessment. No measured accuracy or hardware results. Reconstructed code, not recovered original implementation.
## Technical references
[OpenCV documentation](https://docs.opencv.org/4.x/) and [ONNX](https://onnx.ai/). No third-party project code copied.
