

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_model_endpoint_v1response import GetModelEndpointV1Response


class ListModelEndpointsV1Response(UniversalBaseModel):
    model_endpoints: typing.List[GetModelEndpointV1Response]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
