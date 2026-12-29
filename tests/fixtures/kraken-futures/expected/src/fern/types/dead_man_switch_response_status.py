

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DeadManSwitchResponseStatus(UniversalBaseModel):
    """
    The status of the switch.
    """

    current_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="currentTime"),
        pydantic.Field(alias="currentTime", description="The server date and time when the request was received."),
    ] = None
    """
    The server date and time when the request was received.
    """

    trigger_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="triggerTime"),
        pydantic.Field(alias="triggerTime", description="The server date and time when the switch will be activated."),
    ] = None
    """
    The server date and time when the switch will be activated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
