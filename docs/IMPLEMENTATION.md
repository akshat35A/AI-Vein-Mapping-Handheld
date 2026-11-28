# Handheld vein visualization
Reconstructed experimental computer-vision baseline, not a trained AI model or medical device. Does not select an optimal vein or guide needle insertion.
Architecture: NIR-sensitive camera + appropriately rated illumination -> USB video -> CLAHE -> black-hat contrast -> threshold mask -> display.
Install Python 3.10+, pip install -r requirements.txt, run python src/main.py --camera 0. Press q to exit.
Use non-human test targets with dark branching patterns to evaluate segmentation. A normal RGB webcam may not capture NIR features. Illumination safety and camera spectral response require verification. No clinical or hardware validation claimed. Future work: consented datasets, trained segmentation model, independent clinical validation, optical safety assessment.
