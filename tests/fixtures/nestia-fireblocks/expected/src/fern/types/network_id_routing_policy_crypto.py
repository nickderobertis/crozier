

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .custom_crypto_routing_dest_dst_type import CustomCryptoRoutingDestDstType


class NetworkIdRoutingPolicyCrypto_Custom(UniversalBaseModel):
    scheme: typing.Literal["CUSTOM"] = "CUSTOM"
    dst_type: typing_extensions.Annotated[
        CustomCryptoRoutingDestDstType, FieldMetadata(alias="dstType"), pydantic.Field(alias="dstType")
    ]
    dst_id: typing_extensions.Annotated[str, FieldMetadata(alias="dstId"), pydantic.Field(alias="dstId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class NetworkIdRoutingPolicyCrypto_None(UniversalBaseModel):
    scheme: typing.Literal["NONE"] = "NONE"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


NetworkIdRoutingPolicyCrypto = typing_extensions.Annotated[
    typing.Union[NetworkIdRoutingPolicyCrypto_Custom, NetworkIdRoutingPolicyCrypto_None],
    pydantic.Field(discriminator="scheme"),
]
