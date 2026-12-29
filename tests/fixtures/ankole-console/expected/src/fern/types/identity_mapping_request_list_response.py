

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identity_mapping_request_item import IdentityMappingRequestItem


class IdentityMappingRequestListResponse(UniversalBaseModel):
    identity_mapping_requests: typing.List[IdentityMappingRequestItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
