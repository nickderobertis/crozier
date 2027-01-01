

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .category import Category
from .manufacturer_object import ManufacturerObject
from .product_guid import ProductGuid
from .product_name import ProductName
from .serial_number import SerialNumber


class ProductObject(UniversalBaseModel):
    """
    Product information
    """

    manufacturer: typing.Optional[ManufacturerObject] = None
    product_guid: typing_extensions.Annotated[
        typing.Optional[ProductGuid], FieldMetadata(alias="productGuid"), pydantic.Field(alias="productGuid")
    ] = None
    product_name: typing_extensions.Annotated[
        typing.Optional[ProductName], FieldMetadata(alias="productName"), pydantic.Field(alias="productName")
    ] = None
    product_type: typing_extensions.Annotated[
        typing.Optional[Category], FieldMetadata(alias="productType"), pydantic.Field(alias="productType")
    ] = None
    serial_number: typing_extensions.Annotated[
        typing.Optional[SerialNumber], FieldMetadata(alias="serialNumber"), pydantic.Field(alias="serialNumber")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
