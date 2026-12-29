

import typing

from ...types.book_source import BookSource
from ...types.source_urls_document import SourceUrlsDocument

ImportBookSourcesRequestPayload = typing.Union[BookSource, typing.List[BookSource], SourceUrlsDocument]
