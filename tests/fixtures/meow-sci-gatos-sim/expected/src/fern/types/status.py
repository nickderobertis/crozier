

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accessor_health import AccessorHealth


class Status(UniversalBaseModel):
    """
    Integration health and the hosting transport's bindings (`/v1/status`, MQTT `gatos/status`).
    """

    game_version: typing.Optional[str] = None
    sample_rate_hz: typing.Optional[float] = None
    accessors: typing.Optional[typing.List[AccessorHealth]] = pydantic.Field(default=None)
    """
    Degraded integration accessors; empty when all healthy.
    """

    control: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether control writes are currently enabled.
    """

    debug: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether the debug namespace is enabled.
    """

    transports: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable line of bound transport ports.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
