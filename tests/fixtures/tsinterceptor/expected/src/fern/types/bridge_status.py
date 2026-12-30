

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bridge_status_configuration import BridgeStatusConfiguration


class BridgeStatus(UniversalBaseModel):
    running: typing.Optional[bool] = None
    configuration: typing.Optional[BridgeStatusConfiguration] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
