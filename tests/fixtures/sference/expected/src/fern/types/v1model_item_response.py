

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_capabilities import ModelCapabilities
from .v1model_item_response_modality import V1ModelItemResponseModality
from .v1model_item_response_object import V1ModelItemResponseObject
from .v1model_pricing import V1ModelPricing


class V1ModelItemResponse(UniversalBaseModel):
    id: str
    object: typing.Optional[V1ModelItemResponseObject] = None
    created: int
    owned_by: typing.Optional[str] = None
    display_name: str
    modality: typing.Optional[V1ModelItemResponseModality] = None
    capabilities: typing.Optional[ModelCapabilities] = None
    context_tokens: typing.Optional[int] = None
    provider: typing.Optional[str] = None
    pricing: typing.Optional[V1ModelPricing] = None
    released: typing.Optional[str] = None
    alias_of: typing.Optional[str] = None
    retires_on: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
