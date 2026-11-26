from enum import Enum
import re

class BlockType(Enum):
    PARAGRAPH = "p"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str) -> list[str]:
    outList = markdown.split("\n\n")
    outList = list(map(lambda x: x.strip(), outList ))
    for element in outList:
        if element == "":
            outList.remove(element)

    return outList

def block_to_block_type(block: str) -> BlockType:
    heading = len(re.findall(r"#+\s", block)) > 0

    if heading:
        return BlockType.HEADING

    if block.startswith("```\n") and block.endswith("\n```"):
        return BlockType.CODE

    quote = len(re.findall(r">.+\S+", block)) > 0

    if quote:
        return BlockType.QUOTE

    unordered_list = len(re.findall(r"- .+\s", block)) > 0

    if unordered_list:
        return BlockType.UNORDERED_LIST

    ordered_list = len(re.findall(r"\d+\. .+", block)) > 0

    if ordered_list:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH

def extract_title(markdown: str) -> str:
    blocks = markdown_to_blocks(markdown)
    for block in blocks:
        if block_to_block_type(block) == BlockType.HEADING and block.startswith("# "):
            return block[2:].strip()
    raise Exception("No title found in the markdown. The title should be the first heading starting with '# '.")