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
