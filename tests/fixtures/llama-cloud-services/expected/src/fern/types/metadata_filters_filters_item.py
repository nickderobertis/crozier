

from __future__ import annotations

import typing

from .metadata_filter import MetadataFilter

if typing.TYPE_CHECKING:
    from .metadata_filters import MetadataFilters
MetadataFiltersFiltersItem = typing.Union[MetadataFilter, "MetadataFilters"]
