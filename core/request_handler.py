import requests
import logging
from typing import Optional, Dict, Any

logger = logging.getLogger("IDOR_Automator")

class RequestHandler:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.session = requests.Session()
        self.proxies = config.get("general", {}).get("proxies", {})
        self.timeout = config.get("general", {}).get("timeout", 10)
        self.headers = {"User-Agent": config.get("general", {}).get("user_agent", "IDOR-Automator/1.0")}
        self.session.headers.update(self.headers)

    def send_request(self, method: str, url: str, headers: Optional[Dict] = None, data: Optional[Any] = None, params: Optional[Dict] = None) -> requests.Response:
        try:
            req_headers = self.headers.copy()
            if headers:
                req_headers.update(headers)
            
            response = self.session.request(
                method=method,
                url=url,
                headers=req_headers,
                data=data,
                params=params,
                proxies=self.proxies,
                timeout=self.timeout,
                verify=False # Often needed for testing
            )
            
            if self.config.get("logging", {}).get("save_raw_requests", False):
                logger.debug(f"Request: {method} {url} Headers: {req_headers} Data: {data}")
            if self.config.get("logging", {}).get("save_raw_responses", False):
                logger.debug(f"Response: {response.status_code} Len: {len(response.content)}")

            return response
        except requests.RequestException as e:
            logger.error(f"Request failed: {e}")
            raise

    def set_auth_token(self, token: str, token_type: str = "Bearer"):
        self.session.headers.update({"Authorization": f"{token_type} {token}"})

    def set_cookies(self, cookies: Dict[str, str]):
        self.session.cookies.update(cookies)
