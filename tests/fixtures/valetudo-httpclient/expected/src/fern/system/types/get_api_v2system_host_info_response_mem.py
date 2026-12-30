

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2SystemHostInfoResponseMem(UniversalBaseModel):
    total: typing.Optional[float] = pydantic.Field(default=None)
    """
    The total amount of memory of the host in bytes
    """

    free: typing.Optional[float] = pydantic.Field(default=None)
    """
    The amount of free memory of the host (free + buffers + caches) in bytes
    """

    valetudo_current: typing.Optional[float] = pydantic.Field(default=None)
    """
    The current Valetudo RSS in bytes
    """

    valetudo_max: typing.Optional[float] = pydantic.Field(default=None)
    """
    The maximum observed RSS of the running Valetudo instances in bytes
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
