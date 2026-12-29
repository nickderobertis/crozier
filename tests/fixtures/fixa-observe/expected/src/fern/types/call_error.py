

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CallError(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier for the call error
    """

    seconds_from_start: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="secondsFromStart"),
        pydantic.Field(
            alias="secondsFromStart",
            description="Number of seconds from the start of the call when this error occurred",
        ),
    ]
    """
    Number of seconds from the start of the call when this error occurred
    """

    duration: float = pydantic.Field()
    """
    Duration of the error in seconds
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of the error
    """

    description: str = pydantic.Field()
    """
    Description of the error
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
