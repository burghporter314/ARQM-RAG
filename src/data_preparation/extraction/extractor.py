from typing import Protocol
from src.configuration import TEXT_REPOSITORY
import glob

class Extractor(Protocol):
    '''
    Defines the interface for a basic textual extractor
    '''
    def get_text(self) -> list[str]: ...


class PDFExtractor:
    '''
    Implementation of the Extractor Protocol for a pdf Extractor
    '''
    def get_text(self) -> str:
        return []


class WordExtractor:
    '''
    Implementation of the Extractor Protocol for a word Extractor
    '''
    def get_text(self) -> str:
        return []


class TextExtractor:
    '''
    Implementation of the Extractor Protocol for a text Extractor
    '''
    def get_text(self) -> str:

        results = []

        for dir in glob.glob(TEXT_REPOSITORY + "/*.txt"):
            in_stream = open(dir)
            lines = [line.strip() for line in in_stream if line.strip()]
            results.extend(lines)

        return results