# Barcode Scanner Setup

USB HID-KBW barcode scanner setup and monitoring tools for Linux (Debian).

## Quick Start

1. Connect your USB barcode scanner (HID-KBW mode)
2. Run the scanner monitor:
   ```bash
   python3 scanner.py
   ```
3. Scan barcodes - each will be output as a clean number on its own line

## Files

- `scanner.py` - Main barcode monitoring script
- `WARP.md` - Complete setup documentation and troubleshooting guide

## Hardware Tested

- Scanner: Linux 3.10.14 with dwc2-gadget keyboard (USB ID: 26f1:5651)
- Formats: UPC-A, EAN-8, EAN-13, ISBN, ISSN
- Mode: HID-KBW (Human Interface Device - Keyboard Wedge)

## Output Format

Clean barcode numbers, one per line:
```
889392001785
748927060638
842595106596
```

Perfect for piping to other commands or logging to files.
