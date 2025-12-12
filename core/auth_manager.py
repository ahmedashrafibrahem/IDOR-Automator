from typing import Dict, Optional

class AuthManager:
    def __init__(self):
        self.profiles = {}
        self.current_profile = None

    def add_profile(self, name: str, headers: Optional[Dict] = None, cookies: Optional[Dict] = None, token: Optional[str] = None):
        self.profiles[name] = {
            "headers": headers or {},
            "cookies": cookies or {},
            "token": token
        }

    def get_profile(self, name: str) -> Optional[Dict]:
        return self.profiles.get(name)

    def get_headers(self, name: str) -> Dict:
        profile = self.get_profile(name)
        if not profile:
            return {}
        
        headers = profile["headers"].copy()
        if profile["token"]:
            # Basic assumption, can be customized
            headers["Authorization"] = f"Bearer {profile['token']}"
        return headers

    def get_cookies(self, name: str) -> Dict:
        profile = self.get_profile(name)
        return profile["cookies"] if profile else {}
