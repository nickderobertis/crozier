

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .alert_properties import AlertProperties
from .arm_base_model import ArmBaseModel


class Alert(ArmBaseModel):
    """
    Alert on the data box edge/gateway device.
    """

    properties: typing.Optional[AlertProperties] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
