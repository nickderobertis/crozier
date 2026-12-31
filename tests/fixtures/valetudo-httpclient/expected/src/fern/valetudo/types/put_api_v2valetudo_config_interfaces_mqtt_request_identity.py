

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PutApiV2ValetudoConfigInterfacesMqttRequestIdentity(UniversalBaseModel):
    identifier: typing.Optional[str] = pydantic.Field(default=None)
    """
    The desired machine-readable name of the robot. Used in MQTT topics. Defaults to the auto-generated machine ID
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
