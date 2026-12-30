

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .metadata import Metadata
from .result_debug_info import ResultDebugInfo
from .snippet import Snippet


class SearchResult(UniversalBaseModel):
    """
    Results containing indexed information for a document.
    """

    clustered_results: typing_extensions.Annotated[
        typing.Optional[typing.List["SearchResult"]],
        FieldMetadata(alias="clusteredResults"),
        pydantic.Field(
            alias="clusteredResults",
            description="If source is clustered, provide list of clustered results. There will only be one level of clustered results. If current source is not enabled for clustering, this field will be empty.",
        ),
    ] = None
    """
    If source is clustered, provide list of clustered results. There will only be one level of clustered results. If current source is not enabled for clustering, this field will be empty.
    """

    debug_info: typing_extensions.Annotated[
        typing.Optional[ResultDebugInfo],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="Debugging information about this search result."),
    ] = None
    """
    Debugging information about this search result.
    """

    metadata: typing.Optional[Metadata] = pydantic.Field(default=None)
    """
    Metadata of the search result.
    """

    snippet: typing.Optional[Snippet] = pydantic.Field(default=None)
    """
    The concatenation of all snippets (summaries) available for this result.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title of the search result.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL of the search result. The URL contains a Google redirect to the actual item. This URL is signed and shouldn't be changed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(SearchResult)
