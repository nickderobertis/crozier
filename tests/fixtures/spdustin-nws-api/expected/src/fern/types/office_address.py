

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .office_address_type import OfficeAddressType


class OfficeAddress(UniversalBaseModel):
    type: typing_extensions.Annotated[
        typing.Optional[OfficeAddressType], FieldMetadata(alias="@type"), pydantic.Field(alias="@type")
    ] = None
    street_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="streetAddress"), pydantic.Field(alias="streetAddress")
    ] = None
    address_locality: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="addressLocality"), pydantic.Field(alias="addressLocality")
    ] = None
    address_region: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="addressRegion"), pydantic.Field(alias="addressRegion")
    ] = None
    postal_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
