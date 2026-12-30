

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .date import Date


class SearchApplicationSessionStats(UniversalBaseModel):
    date: typing.Optional[Date] = pydantic.Field(default=None)
    """
    The date for which session stats were calculated. Stats are calculated on the following day, close to midnight PST, and then returned.
    """

    search_sessions_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="searchSessionsCount"),
        pydantic.Field(alias="searchSessionsCount", description="The count of search sessions on the day"),
    ] = None
    """
    The count of search sessions on the day
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
