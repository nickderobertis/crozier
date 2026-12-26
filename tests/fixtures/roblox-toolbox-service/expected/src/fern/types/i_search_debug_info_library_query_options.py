

import typing

from .library_query_options import LibraryQueryOptions
from .query_option_config_element import QueryOptionConfigElement

ISearchDebugInfoLibraryQueryOptions = typing.Union[
    typing.Optional[LibraryQueryOptions], typing.Optional[QueryOptionConfigElement]
]
