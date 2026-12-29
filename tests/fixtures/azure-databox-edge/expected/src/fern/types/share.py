

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .arm_base_model import ArmBaseModel
from .share_properties import ShareProperties


class Share(ArmBaseModel):
    """
    Represents a share on the  Data Box Edge/Gateway device.
    """

    properties: ShareProperties

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
