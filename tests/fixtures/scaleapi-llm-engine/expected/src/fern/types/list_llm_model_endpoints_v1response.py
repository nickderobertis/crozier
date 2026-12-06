

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_llm_model_endpoint_v1response import GetLlmModelEndpointV1Response


class ListLlmModelEndpointsV1Response(UniversalBaseModel):
    model_endpoints: typing.List[GetLlmModelEndpointV1Response]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
