

import typing

from .failed_structured_page import FailedStructuredPage
from .structured_result_page import StructuredResultPage

StructuredResultPagesItem = typing.Union[StructuredResultPage, FailedStructuredPage]
