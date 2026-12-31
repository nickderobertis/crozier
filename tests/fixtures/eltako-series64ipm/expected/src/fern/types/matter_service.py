

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .matter_configuration import MatterConfiguration
from .matter_service_device import MatterServiceDevice


class MatterService(UniversalBaseModel):
    """
    Matter Service Object
    """

    configuration: typing.Optional[MatterConfiguration] = None
    devices: typing.Optional[typing.List[MatterServiceDevice]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
