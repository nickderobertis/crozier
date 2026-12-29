

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .receiver_information import ReceiverInformation


class BasicCapabilitiesMid(UniversalBaseModel):
    dish_elevation_limit_deg: int
    receiver_information: typing.List[ReceiverInformation]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
