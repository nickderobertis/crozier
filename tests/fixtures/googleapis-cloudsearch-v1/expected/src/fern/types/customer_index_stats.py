

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date import Date
from .item_count_by_status import ItemCountByStatus


class CustomerIndexStats(UniversalBaseModel):
    """
    Aggregation of items by status code as of the specified date.
    """

    date: typing.Optional[Date] = pydantic.Field(default=None)
    """
    The date for which statistics were calculated.
    """

    item_count_by_status: typing_extensions.Annotated[
        typing.Optional[typing.List[ItemCountByStatus]],
        FieldMetadata(alias="itemCountByStatus"),
        pydantic.Field(alias="itemCountByStatus", description="Number of items aggregrated by status code."),
    ] = None
    """
    Number of items aggregrated by status code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
