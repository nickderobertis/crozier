

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .custom_fiat_routing_dest_dst_type import CustomFiatRoutingDestDstType


class CustomFiatRoutingDest(UniversalBaseModel):
    dst_type: typing_extensions.Annotated[
        CustomFiatRoutingDestDstType,
        FieldMetadata(alias="dstType"),
        pydantic.Field(alias="dstType", description="The fiat account the funds are being sent to."),
    ]
    """
    The fiat account the funds are being sent to.
    """

    dst_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="dstId"),
        pydantic.Field(alias="dstId", description="The ID of the fiat account the funds are being sent to."),
    ]
    """
    The ID of the fiat account the funds are being sent to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
