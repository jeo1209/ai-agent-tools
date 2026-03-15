import logging
import sys
from datetime import datetime

def setup_logger(name: str = "agent") -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if logger.handlers:
        return logger

    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.INFO)

    formatter = logging.Formatter(
        fmt="[%(asctime)s] %(levelname)s → %(message)s",
        datefmt="%H:%M:%S"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    return logger


def log_step(logger: logging.Logger, step: str, detail: str = ""):
    msg = f"🔷 {step}"
    if detail:
        msg += f" | {detail}"
    logger.info(msg)


def log_tool_use(logger: logging.Logger, tool_name: str, query: str):
    logger.info(f"🔧 Tool Used: {tool_name} | Query: {query}")


def log_critique(logger: logging.Logger, score: float, action: str):
    logger.info(f"🧠 Self-Critique Score: {score:.2f} | Action: {action}")


def log_final(logger: logging.Logger, answer: str):
    logger.info(f"✅ Final Answer: {answer[:100]}...")