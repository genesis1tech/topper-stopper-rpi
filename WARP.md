# Project Documentation - WARP.md

## Barcode Scanner Setup

### Hardware Configuration
- **Scanner Model**: Linux 3.10.14 with dwc2-gadget keyboard
- **USB ID**: 26f1:5651
- **Serial**: 00000000 (current scanner)
- **Connection Mode**: HID-KBW (Human Interface Device - Keyboard Wedge)
- **Supported Formats**: UPC/EAN/ISSN/ISBN codes

### System Detection
- **USB Device**: Bus 001 Device 014 (may vary)
- **Input Device**: `/dev/input/event4` (may change to event5 when reconnected)
- **Symbolic Link**: `/dev/input/by-id/usb-Linux_3.10.14_with_dwc2-gadget_keyboard_00000000-event-kbd`

### Setup Verification Commands

#### Check USB Detection
```bash
lsusb | grep -i keyboard
# Expected: Bus 001 Device XXX: ID 26f1:5651 Linux 3.10.14 with dwc2-gadget keyboard
```

#### Check Input Device
```bash
ls -la /dev/input/by-id/ | grep keyboard
# Expected: usb-Linux_3.10.14_with_dwc2-gadget_keyboard_00000000-event-kbd -> ../eventX
```

#### View Device Details
```bash
cat /proc/bus/input/devices | grep -A 10 -B 5 "26f1"
```

### Testing the Scanner

#### Method 1: Direct Device Monitoring (Most Reliable)
```python
#!/usr/bin/env python3
import struct
import select

def monitor_barcode_scanner():
    EVENT_SIZE = struct.calcsize('llHHI')
    EVENT_TYPE_KEY = 1
    
    # Key code to character mapping
    key_map = {
        2: '1', 3: '2', 4: '3', 5: '4', 6: '5',
        7: '6', 8: '7', 9: '8', 10: '9', 11: '0',
        28: '\n',  # Enter
    }
    
    with open('/dev/input/event4', 'rb') as f:  # Adjust eventX as needed
        current_barcode = ""
        
        while True:
            if select.select([f], [], [], 0.1)[0]:
                data = f.read(EVENT_SIZE)
                if len(data) < EVENT_SIZE:
                    continue
                    
                _, _, event_type, code, value = struct.unpack('llHHI', data)
                
                if event_type == EVENT_TYPE_KEY and value == 1:
                    key_char = key_map.get(code)
                    if key_char:
                        if key_char == '\n':
                            if current_barcode:
                                print(current_barcode)
                                current_barcode = ""
                        else:
                            current_barcode += key_char

if __name__ == "__main__":
    monitor_barcode_scanner()
```

#### Method 2: Raw Event Monitoring
```bash
# Monitor raw input events
timeout 10s cat /dev/input/event4 | hexdump -C
```

#### Method 3: Using evtest
```bash
# Install evtest if needed: sudo apt install evtest
evtest /dev/input/event4
```

### Successful Test Results

**Verified Barcode Types:**
- UPC-A (12-digit): `889392001785`, `748927060638`, `842595106596`, `051000272935`, `025000058011`
- EAN-8 (8-digit): `07811801`

**Scanner Features Confirmed:**
- ✅ Proper HID-KBW keyboard emulation
- ✅ Automatic Enter key after each scan
- ✅ Fast scanning response
- ✅ Multiple barcode format support
- ✅ Consistent device detection

### Troubleshooting

#### Scanner Not Detected
1. Check USB connection: `lsusb`
2. Verify permissions: User should be in `input` group
3. Check for device conflicts

#### No Barcode Output in Terminal
- The scanner works at the raw input level
- Use the Python monitoring script above
- Terminal input may not capture the events directly
- Scanner sends keyboard events correctly (verified with hexdump)

#### Device Path Changes
- Device may switch between `/dev/input/event4` and `/dev/input/event5` on reconnection
- Use the symbolic link: `/dev/input/by-id/usb-Linux_3.10.14_with_dwc2-gadget_keyboard_00000000-event-kbd`

### Integration Notes

For application integration:
1. Monitor the input device directly (most reliable)
2. Parse keyboard events for barcode data
3. Look for Enter key (code 28) to detect end of barcode
4. Handle device path changes by monitoring udev events

### Hardware Notes
- Scanner operates in HID-KBW mode (appears as keyboard to system)
- No special drivers required
- Plug-and-play operation
- Device serial may change between different physical scanners

---
*Last updated: 2025-01-16 - Scanner successfully configured and tested*
