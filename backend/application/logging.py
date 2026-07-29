from logging import INFO, Logger, basicConfig, getLogger


# Configure logging
def get_logger(name: str) -> Logger:
    basicConfig(
        level=INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )
    return getLogger(name)
