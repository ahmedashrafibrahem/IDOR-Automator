from difflib import SequenceMatcher
import requests

class ResponseAnalyzer:
    def __init__(self, config=None):
        self.similarity_threshold = 0.95
        if config:
            self.similarity_threshold = config.get("detection", {}).get("similarity_threshold", 0.95)

    def analyze_responses(self, base_response: requests.Response, test_response: requests.Response):
        """
        Compare a test response (mutation) with a base response (authorized or unauthorized).
        Returns a dict with analysis results.
        """
        result = {
            "status_code_changed": base_response.status_code != test_response.status_code,
            "length_diff": abs(len(base_response.content) - len(test_response.content)),
            "similarity": SequenceMatcher(None, base_response.text, test_response.text).ratio(),
            "is_potentially_vulnerable": False
        }

        # Simple heuristic:
        # If status code is 200/201 and similarity is LOW compared to an "Error/Unauthorized" baseline,
        # OR if similarity is HIGH compared to an "Authorized" baseline (if we had one to compare against).
        
        # Here we assume we are comparing against the "original authorized" request's response
        # or an "unauthorized" baseline?
        # Usually, we compare:
        # 1. Attacker requests Resource A (Authorized) -> Baseline
        # 2. Attacker requests Resource B (Unauthorized) -> Test
        
        # If Test is very similar to Baseline, we might have successfully accessed Resource B.
        # But wait, Resource B might be different content.
        
        # Better approach:
        # Compare Test Response (Attacker accessing Victim Object) vs Victim accessing Victim Object (Ground Truth).
        # But we usually don't have the Victim's session.
        
        # Standard IDOR check without victim session:
        # Compare "Attacker requesting Own Object" vs "Attacker requesting Other Object".
        # If responses are too similar, it might be IDOR (success), OR it might be "200 OK - Access Denied" page.
        # So we need to detect "Error" pages.
        
        # For this logic, we'll flag if status is 2XX.
        if test_response.status_code in [200, 201, 202]:
             result["is_potentially_vulnerable"] = True
        
        return result
