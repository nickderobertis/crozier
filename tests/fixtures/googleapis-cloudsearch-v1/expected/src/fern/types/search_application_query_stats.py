

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date import Date
from .query_count_by_status import QueryCountByStatus


class SearchApplicationQueryStats(UniversalBaseModel):
    """
    Search application level query stats per date
    """

    date: typing.Optional[Date] = pydantic.Field(default=None)
    """
    The date for which query stats were calculated. Stats calculated on the next day close to midnight are returned.
    """

    query_count_by_status: typing_extensions.Annotated[
        typing.Optional[typing.List[QueryCountByStatus]],
        FieldMetadata(alias="queryCountByStatus"),
        pydantic.Field(alias="queryCountByStatus"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
