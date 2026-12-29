

import typing

from .failed_markdown_page import FailedMarkdownPage
from .markdown_result_page import MarkdownResultPage

MarkdownResultPagesItem = typing.Union[MarkdownResultPage, FailedMarkdownPage]
