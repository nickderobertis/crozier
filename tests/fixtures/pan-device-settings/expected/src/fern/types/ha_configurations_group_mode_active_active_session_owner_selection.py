

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HaConfigurationsGroupModeActiveActiveSessionOwnerSelection(UniversalBaseModel):
    """
    Session owner selection method (choose one)
    """

    primary_device: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Primary device owns all sessions
    """

    first_packet: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Device receiving first packet owns session
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
