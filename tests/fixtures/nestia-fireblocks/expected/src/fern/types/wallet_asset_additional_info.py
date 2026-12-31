

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WalletAssetAdditionalInfo(UniversalBaseModel):
    account_holder_given_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountHolderGivenName"),
        pydantic.Field(alias="accountHolderGivenName"),
    ] = None
    account_holder_surname: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountHolderSurname"), pydantic.Field(alias="accountHolderSurname")
    ] = None
    account_holder_city: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountHolderCity"), pydantic.Field(alias="accountHolderCity")
    ] = None
    account_holder_country: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountHolderCountry"), pydantic.Field(alias="accountHolderCountry")
    ] = None
    account_holder_address1: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountHolderAddress1"),
        pydantic.Field(alias="accountHolderAddress1"),
    ] = None
    account_holder_address2: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountHolderAddress2"),
        pydantic.Field(alias="accountHolderAddress2"),
    ] = None
    account_holder_district: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountHolderDistrict"),
        pydantic.Field(alias="accountHolderDistrict"),
    ] = None
    account_holder_postal_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountHolderPostalCode"),
        pydantic.Field(alias="accountHolderPostalCode"),
    ] = None
    aba_routing_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="abaRoutingNumber"), pydantic.Field(alias="abaRoutingNumber")
    ] = None
    aba_account_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="abaAccountNumber"), pydantic.Field(alias="abaAccountNumber")
    ] = None
    aba_country: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="abaCountry"), pydantic.Field(alias="abaCountry")
    ] = None
    iban: typing.Optional[str] = None
    iban_city: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ibanCity"), pydantic.Field(alias="ibanCity")
    ] = None
    iban_country: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ibanCountry"), pydantic.Field(alias="ibanCountry")
    ] = None
    spei_clabe: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="speiClabe"), pydantic.Field(alias="speiClabe")
    ] = None
    spei_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="speiName"), pydantic.Field(alias="speiName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
