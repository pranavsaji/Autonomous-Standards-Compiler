from __future__ import annotations
import re
from src.standards.parsers.base import StandardParser

class SOC2Parser(StandardParser):
    def name(self) -> str:
        return "soc2"

    def normalize(self, raw_text: str) -> str:
        # minimal cleanup; real impl would split CC criteria, map to taxonomy
        txt = re.sub(r"\s+", " ", raw_text).strip()
        return txt
