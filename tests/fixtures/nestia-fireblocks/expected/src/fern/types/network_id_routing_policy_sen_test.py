

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .custom_fiat_routing_dest_dst_type import CustomFiatRoutingDestDstType


class NetworkIdRoutingPolicySenTest_None(UniversalBaseModel):
    scheme: typing.Literal["NONE"] = "NONE"

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class NetworkIdRoutingPolicySenTest_Custom(UniversalBaseModel):
    scheme: typing.Literal["CUSTOM"] = "CUSTOM"
    dst_type: typing_extensions.Annotated[
        CustomFiatRoutingDestDstType, FieldMetadata(alias="dstType"), pydantic.Field(alias="dstType")
    ]
    dst_id: typing_extensions.Annotated[str, FieldMetadata(alias="dstId"), pydantic.Field(alias="dstId")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


NetworkIdRoutingPolicySenTest = typing_extensions.Annotated[
    typing.Union[NetworkIdRoutingPolicySenTest_None, NetworkIdRoutingPolicySenTest_Custom],
    pydantic.Field(discriminator="scheme"),
]
