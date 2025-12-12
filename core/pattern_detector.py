import re
import base64
import uuid

class PatternDetector:
    def __init__(self):
        pass

    def detect_pattern(self, value):
        value_str = str(value)

        # 1. Integer
        if value_str.isdigit():
            return "INTEGER"
        
        # 2. UUID
        try:
            uuid.UUID(value_str)
            return "UUID"
        except ValueError:
            pass

        # 3. Base64
        # Weak check: must be valid base64 and decode to something meaningful? 
        # For now, just check if it decodes cleanly and has enough length.
        if len(value_str) > 4 and re.match(r'^[A-Za-z0-9+/=]+$', value_str):
             try:
                 decoded = base64.b64decode(value_str, validate=True)
                 # Check if decoded is printable or meaningful
                 # This is tricky without context, assuming it might be base64 if it decodes.
                 return "BASE64"
             except:
                 pass
        
        # 4. Hex MD5/SHA
        if re.match(r'^[a-fA-F0-9]{32}$', value_str):
            return "MD5"
        if re.match(r'^[a-fA-F0-9]{40}$', value_str):
            return "SHA1"

        return "UNKNOWN"
