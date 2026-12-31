

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .base_endpointv2 import BaseEndpointv2
from .dfsp_ingress import DfspIngress


class CreateDfspIngressRes(BaseEndpointv2, DfspIngress):
    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
