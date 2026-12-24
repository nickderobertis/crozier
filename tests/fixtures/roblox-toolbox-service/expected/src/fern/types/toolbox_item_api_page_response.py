

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .toolbox_item import ToolboxItem


class ToolboxItemApiPageResponse(UniversalBaseModel):
    """
    The API standard pagination response. This is supposed to only be used for public endpoints.
    """

    previous_page_cursor: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="previousPageCursor"),
        pydantic.Field(
            alias="previousPageCursor",
            description="Gets or sets the exclusive start key for the previous page of results.",
        ),
    ] = None
    """
    Gets or sets the exclusive start key for the previous page of results.
    """

    next_page_cursor: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextPageCursor"),
        pydantic.Field(
            alias="nextPageCursor", description="Gets or sets the exclusive start key for the next page of results."
        ),
    ] = None
    """
    Gets or sets the exclusive start key for the next page of results.
    """

    data: typing.Optional[typing.List[typing.Optional[ToolboxItem]]] = pydantic.Field(default=None)
    """
    Gets or sets the data of the array.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
