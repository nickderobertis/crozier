

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ServerListMetadata(UniversalBaseModel):
    next_cursor: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextCursor"),
        pydantic.Field(
            alias="nextCursor",
            description="Pagination cursor for retrieving the next page of results.\nUse this exact value in the `cursor` query parameter of your next request. If null or empty, there are no more results.",
        ),
    ] = None
    """
    Pagination cursor for retrieving the next page of results.
    Use this exact value in the `cursor` query parameter of your next request. If null or empty, there are no more results.
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    Number of items in current page
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
