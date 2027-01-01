

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .category import Category
from .feature_object import FeatureObject
from .product_guid import ProductGuid
from .product_name import ProductName


class ProductObjectDb(UniversalBaseModel):
    """
    List of all supported products (including their meta data) of the SERIES 64-IPM.
    """

    category: typing.Optional[Category] = None
    channels: typing.Optional[float] = pydantic.Field(default=None)
    """
    Number of individually controllable channels of the device.
    """

    features: typing.Optional[typing.List[FeatureObject]] = pydantic.Field(default=None)
    """
    Meta-data container for functionalities a particular product is composed of.
    """

    name: typing.Optional[ProductName] = None
    product_guid: typing_extensions.Annotated[
        typing.Optional[ProductGuid], FieldMetadata(alias="productGuid"), pydantic.Field(alias="productGuid")
    ] = None
    profile: typing.Optional[str] = pydantic.Field(default=None)
    """
    A descriptive name that indicates what type of product it is and what features the product is composed of.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
