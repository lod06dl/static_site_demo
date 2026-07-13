from enum import Enum
from logging import raiseExceptions
from sys import exception
import re

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"



def block_to_block_type(mkdn):
    mkdn = mkdn.strip()
    lines = [line.strip() for line in mkdn.splitlines() if line.strip()]

    if re.search(r'^#{1,6}\s', mkdn):
        return BlockType.HEADING
    elif re.search(r'^```\n[\S\s]*```', mkdn):
        return BlockType.CODE
    elif re.search(r'^>.', mkdn):
        return BlockType.QUOTE
    elif all(re.search(r'^\-\s+.*$', m) for m in lines):
        return BlockType.UNORDERED_LIST
    elif all(re.search(r'^\d+\.\s+.*$', m) for m in lines):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH
