"""FactGuard Services Package.
"""

from engines.detector import DetectorService
from engines.heuristics import HeuristicsEngine
from engines.lexicons import LexiconStore
from engines.ml_pipeline import MLPipeline, clean_text
from engines.scraper import extract_text_from_html, scrape_url

__all__ = [
    "DetectorService",
    "HeuristicsEngine",
    "LexiconStore",
    "MLPipeline",
    "clean_text",
    "extract_text_from_html",
    "scrape_url",
]
