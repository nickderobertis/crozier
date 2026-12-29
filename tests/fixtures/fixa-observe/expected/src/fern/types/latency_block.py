

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LatencyBlock(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the latency block
    """

    seconds_from_start: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="secondsFromStart"),
        pydantic.Field(
            alias="secondsFromStart",
            description="Number of seconds from the start of the call when this latency block occurred",
        ),
    ]
    """
    Number of seconds from the start of the call when this latency block occurred
    """

    duration: float = pydantic.Field()
    """
    Duration of the latency block in seconds
    """

    call_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="callId"), pydantic.Field(alias="callId", description="ID of the associated call")
    ]
    """
    ID of the associated call
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
