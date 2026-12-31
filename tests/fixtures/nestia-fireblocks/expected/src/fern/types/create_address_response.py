

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateAddressResponse(UniversalBaseModel):
    address: typing.Optional[str] = None
    legacy_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="legacyAddress"), pydantic.Field(alias="legacyAddress")
    ] = None
    enterprise_address: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="enterpriseAddress"), pydantic.Field(alias="enterpriseAddress")
    ] = None
    tag: typing.Optional[str] = None
    bip44address_index: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="bip44AddressIndex"), pydantic.Field(alias="bip44AddressIndex")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
