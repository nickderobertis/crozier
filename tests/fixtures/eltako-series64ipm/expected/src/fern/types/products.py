

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .product_object_db import ProductObjectDb
from .version_object import VersionObject


class Products(UniversalBaseModel):
    """
    List of all supported products of the SERIES 64-IPM.
    """

    data_version: typing_extensions.Annotated[
        typing.Optional[VersionObject], FieldMetadata(alias="dataVersion"), pydantic.Field(alias="dataVersion")
    ] = None
    products: typing.Optional[typing.List[ProductObjectDb]] = None
    schema_version: typing_extensions.Annotated[
        typing.Optional[VersionObject], FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
