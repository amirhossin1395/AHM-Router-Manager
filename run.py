"""Start the AHM Router Manager local dashboard."""
import sys
from pathlib import Path

# Allow running directly from a source checkout without installation.
sys.path.insert(0, str(Path(__file__).parent / "src"))

from ahm_router_manager.server import main

if __name__ == "__main__":
    main()
