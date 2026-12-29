

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .item import Item


class SearchItemsByViewUrlResponse(UniversalBaseModel):
    items: typing.Optional[typing.List[Item]] = None
    next_page_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageToken"),
        pydantic.Field(
            alias="nextPageToken",
            description="Token to retrieve the next page of results, or empty if there are no more results in the list.",
        ),
    ] = None
    """
    Token to retrieve the next page of results, or empty if there are no more results in the list.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(SearchItemsByViewUrlResponse)
