

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .offset_pagination_meta_pagination_mode import OffsetPaginationMetaPaginationMode


class OffsetPaginationMetaPagination(UniversalBaseModel):
    mode: OffsetPaginationMetaPaginationMode
    next_offset: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="nextOffset"),
        pydantic.Field(alias="nextOffset", description="Null when `hasMore` is false."),
    ] = None
    """
    Null when `hasMore` is false.
    """

    next_cursor: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nextCursor"),
        pydantic.Field(
            alias="nextCursor",
            description="Always null — these endpoints are offset-paginated, never cursor-paginated.",
        ),
    ] = None
    """
    Always null — these endpoints are offset-paginated, never cursor-paginated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
