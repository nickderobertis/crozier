

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CursorPages(UniversalBaseModel):
    page: typing.Optional[int] = pydantic.Field(default=None)
    """
    Current page starting from 1.
    """

    next: typing.Optional[int] = pydantic.Field(default=None)
    """
    Next page number, it is not set on the last page.
    """

    previous: typing.Optional[int] = pydantic.Field(default=None)
    """
    Previous page number, it is not set on the first page.
    """

    last: typing.Optional[int] = pydantic.Field(default=None)
    """
    Last page number.
    """

    per_page: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="perPage"),
        pydantic.Field(alias="perPage", description="How many items are displayed in the page."),
    ] = None
    """
    How many items are displayed in the page.
    """

    total_items: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="totalItems"),
        pydantic.Field(alias="totalItems", description="Total items found by the given query."),
    ]
    """
    Total items found by the given query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
