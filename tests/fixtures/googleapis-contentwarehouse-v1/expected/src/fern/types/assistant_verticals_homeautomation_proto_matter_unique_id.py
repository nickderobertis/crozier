

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantVerticalsHomeautomationProtoMatterUniqueId(UniversalBaseModel):
    """
    Matter unique Id. These values are provided by the device.
    """

    product_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="productId"), pydantic.Field(alias="productId")
    ] = None
    unique_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uniqueId"), pydantic.Field(alias="uniqueId")
    ] = None
    vendor_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="vendorId"), pydantic.Field(alias="vendorId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
