

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .imperialpoint_v1update_point_request_bi_rate_per_hour import ImperialpointV1UpdatePointRequestBiRatePerHour


class ImperialpointV1UpdatePointRequest(UniversalBaseModel):
    id: str
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    bi_rate_per_hour: typing.Optional[ImperialpointV1UpdatePointRequestBiRatePerHour] = None
    tree_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
