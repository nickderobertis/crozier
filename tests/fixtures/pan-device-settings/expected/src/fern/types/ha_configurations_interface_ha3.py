

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class HaConfigurationsInterfaceHa3(UniversalBaseModel):
    """
    HA3 interface for session synchronization (Active/Active mode)
    """

    port: typing.Optional[str] = pydantic.Field(default=None)
    """
    HA3 port
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
