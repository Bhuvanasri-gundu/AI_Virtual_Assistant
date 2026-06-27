"""Entry point for the AI Virtual Assistant."""

import sys

from assistant import Assistant
from logger import get_logger

log = get_logger(__name__)


def main() -> None:
    """Initialise and run the assistant."""
    log.info("Starting AI Virtual Assistant...")
    try:
        assistant = Assistant()
        assistant.run()
    except KeyboardInterrupt:
        log.info("Interrupted by user.")
        print("\nAssistant stopped by user.")
    except Exception as exc:
        log.critical("Unhandled exception: %s", exc, exc_info=True)
        print(f"Fatal error: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()
