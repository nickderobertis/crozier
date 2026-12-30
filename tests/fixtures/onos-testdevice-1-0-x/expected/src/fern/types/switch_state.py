

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SwitchState(UniversalBaseModel):
    """
    Op state attributes
    """

    connected: typing.Optional[str] = pydantic.Field(default=None)
    """
    status of the port: up|down
    """

    last_connected: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="last-connected"),
        pydantic.Field(alias="last-connected", description="Last known time the switch was connected"),
    ] = None
    """
    Last known time the switch was connected
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
