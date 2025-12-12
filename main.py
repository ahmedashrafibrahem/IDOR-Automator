import argparse
import yaml
import logging
from rich.console import Console
from rich.progress import track
from rich.logging import RichHandler
from core.request_handler import RequestHandler
from core.auth_manager import AuthManager
from core.pattern_detector import PatternDetector
from core.mutation_engine import MutationEngine
from core.response_analyzer import ResponseAnalyzer
from core.report_generator import ReportGenerator

# Setup Rich Console
console = Console()

# Setup Logging
logging.basicConfig(
    level="INFO",
    format="%(message)s",
    datefmt="[%X]",
    handlers=[RichHandler(console=console)]
)
logger = logging.getLogger("IDOR_Automator")
logging.getLogger("requests").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)

def load_config(path="config.yaml"):
    try:
        with open(path, "r") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        logger.warning(f"Config file {path} not found. Using defaults.")
        return {}

def main():
    parser = argparse.ArgumentParser(description="IDOR Automator - Advanced IDOR Discovery Tool")
    parser.add_argument("--url", required=True, help="Target URL with {ID} placeholder (e.g., http://example.com/api/users/{ID})")
    parser.add_argument("--id", required=True, help="A valid ID to analyze and mutate (e.g., 100, user_123)")
    parser.add_argument("--auth", help="Bearer token for authorized requests", default=None)
    parser.add_argument("--method", default="GET", help="HTTP Method (default: GET)")
    parser.add_argument("--config", default="config.yaml", help="Path to config file")
    
    args = parser.parse_args()
    
    config = load_config(args.config)
    
    console.print("[bold blue]IDOR Automator Started[/bold blue]")
    
    # Initialize Core Modules
    req_handler = RequestHandler(config)
    auth_manager = AuthManager()
    pattern_detector = PatternDetector()
    mutation_engine = MutationEngine()
    response_analyzer = ResponseAnalyzer(config)
    report_generator = ReportGenerator(config.get("reporting", {}).get("output_dir", "reports"))
    
    # 1. Analyze ID Pattern
    pattern_type = pattern_detector.detect_pattern(args.id)
    console.print(f"[green]Detected Pattern:[/green] {pattern_type}")
    
    # 2. Generate Mutations
    mutations = mutation_engine.generate_mutations(args.id, pattern_type)
    console.print(f"[green]Generated {len(mutations)} mutations[/green]")
    
    # 3. Test Mutations
    findings = []
    
    # Optional: Baseline Request
    logger.info("Sending baseline request...")
    headers = {}
    if args.auth:
        headers["Authorization"] = f"Bearer {args.auth}"
    
    try:
        baseline_url = args.url.replace("{ID}", args.id).replace("{id}", args.id)
        baseline_resp = req_handler.send_request(args.method, baseline_url, headers=headers)
        console.print(f"Baseline Status: {baseline_resp.status_code}, Length: {len(baseline_resp.content)}")
    except Exception as e:
        console.print(f"[red]Failed to fetch baseline: {e}[/red]")
        return

    for mut_id in track(mutations, description="Testing Mutations..."):
        test_url = args.url.replace("{ID}", mut_id).replace("{id}", mut_id)
        
        try:
            resp = req_handler.send_request(args.method, test_url, headers=headers)
            analysis = response_analyzer.analyze_responses(baseline_resp, resp)
            
            if analysis["is_potentially_vulnerable"]:
                console.print(f"[bold red]POTENTIAL VULNERABILITY FOUND![/bold red] ID: {mut_id} Status: {resp.status_code}")
                findings.append({
                    "url": test_url,
                    "mutation": mut_id,
                    "status": resp.status_code,
                    "analysis": analysis
                })
        except Exception as e:
            logger.error(f"Error testing mutation {mut_id}: {e}")

    # 4. Generate Report
    if findings:
        report_path = report_generator.generate_pdf_report(findings)
        console.print(f"[bold green]Report generated at: {report_path}[/bold green]")
    else:
        console.print("[yellow]No vulnerabilities detected.[/yellow]")

if __name__ == "__main__":
    main()
