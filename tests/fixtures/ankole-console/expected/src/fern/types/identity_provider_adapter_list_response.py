

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identity_provider_adapter_item import IdentityProviderAdapterItem


class IdentityProviderAdapterListResponse(UniversalBaseModel):
    identity_provider_adapters: typing.List[IdentityProviderAdapterItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
