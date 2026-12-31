

import typing

from .search_result import SearchResult

DriveItemSearchResult = typing.Union[SearchResult, typing.Optional[typing.Dict[str, typing.Any]]]
