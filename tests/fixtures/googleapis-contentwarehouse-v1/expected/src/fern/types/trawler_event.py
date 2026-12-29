

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class TrawlerEvent(UniversalBaseModel):
    """
    Event is for logging interesting events that happen during a url fetch. Interesting events include "fetch start", "url rejected", etc. The events are written to binary logs together with the request and reply messages. If the same event occurs multiple times consecutively, We record the time of the first three instances in EarliestTimeStamp but omit the rest. We keep track the total number of occurrences in NumOccurrences and the timestamp of the last occurrence is kept in TimeStamp field.
    """

    id: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="ID"), pydantic.Field(alias="ID")] = None
    msg: typing_extensions.Annotated[typing.Optional[str], FieldMetadata(alias="Msg"), pydantic.Field(alias="Msg")] = (
        None
    )
    num_occurrences: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="NumOccurrences"), pydantic.Field(alias="NumOccurrences")
    ] = None
    oldest_time_stamp_in_us: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="OldestTimeStampInUS"),
        pydantic.Field(alias="OldestTimeStampInUS", description="Limited to 3."),
    ] = None
    """
    Limited to 3.
    """

    time_stamp_in_us: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="TimeStampInUS"), pydantic.Field(alias="TimeStampInUS")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
