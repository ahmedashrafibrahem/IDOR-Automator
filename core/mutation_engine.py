import base64

class MutationEngine:
    def __init__(self):
        pass

    def generate_mutations(self, original_id, pattern_type):
        mutations = []
        
        if pattern_type == "INTEGER":
            try:
                val = int(original_id)
                mutations.append(str(val + 1))
                mutations.append(str(val - 1))
                mutations.append(str(val + 10))
                mutations.append(str(max(0, val - 10)))
                mutations.append("0") 
                mutations.append("1")
                # Common patterns
                mutations.append(str(val * 2))
            except ValueError:
                pass
        
        elif pattern_type == "UUID":
             # UUIDs are hard to guess deterministically without more info,
             # but we can try known fixed UUIDs or nil UUID.
             mutations.append("00000000-0000-0000-0000-000000000000")
             # Attacker might supply their own UUID if they know it (from another account)
             # Here we just put placeholders. In real usage, we should probably take a "target_id" list.
        
        elif pattern_type == "BASE64":
            try:
                decoded = base64.b64decode(original_id).decode('utf-8')
                # Try to mutate underlying value if it looks like an int
                if decoded.isdigit():
                    val = int(decoded)
                    mutations.append(base64.b64encode(str(val + 1).encode()).decode())
                    mutations.append(base64.b64encode(str(val - 1).encode()).decode())
            except:
                 pass
        
        return mutations
