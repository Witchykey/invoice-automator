from __future__ import annotations
from typing import Dict
from dataclasses import dataclass
from loguru import logger
from .ocr import extract_text_with_ocr
from .parsers import parse_invoice

@dataclass
class PipelineConfig:
    path: str
    sink: object  # must implement .write(dict)

class Pipeline:
    def __init__(self, cfg: PipelineConfig):
        self.cfg = cfg

    def execute_one(self, path: str) -> Dict:
        logger.info(f"Processing: {path}")
        text = extract_text_with_ocr(path)
        data = parse_invoice(text)
        data = {**data, "source": path}
        self.cfg.sink.write(data)
        logger.info(f"Done: {path}")
        return data
