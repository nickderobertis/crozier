

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dead_man_switch_response_result import DeadManSwitchResponseResult
from .dead_man_switch_response_status import DeadManSwitchResponseStatus


class DeadManSwitchResponse(UniversalBaseModel):
    server_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="serverTime"),
        pydantic.Field(alias="serverTime", description="Server time in Coordinated Universal Time (UTC)."),
    ] = None
    """
    Server time in Coordinated Universal Time (UTC).
    """

    result: typing.Optional[DeadManSwitchResponseResult] = pydantic.Field(default=None)
    """
    The result of the operation. Always "success".
    """

    status: typing.Optional[DeadManSwitchResponseStatus] = pydantic.Field(default=None)
    """
    The status of the switch.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
