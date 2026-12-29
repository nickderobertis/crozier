

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SsidProperties(UniversalBaseModel):
    """
    Additional configuration parameters for SSID
    """

    autoconnect: typing.Optional[bool] = pydantic.Field(default=None)
    """
    if true, autoconnect for this ssid is enabled
    """

    connected: typing.Optional[bool] = pydantic.Field(default=None)
    """
    show connected ssid
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    Show the current state for the ssid, e.g. wrong password, general problem, ...
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
