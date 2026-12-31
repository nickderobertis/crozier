

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PostExternalWalletsWalletIdAssetIdRequestBodyAdditionalInfoAdditionalInfoAbaAccountNumber(UniversalBaseModel):
    account_holder_given_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="accountHolderGivenName"), pydantic.Field(alias="accountHolderGivenName")
    ]
    account_holder_surname: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountHolderSurname"), pydantic.Field(alias="accountHolderSurname")
    ] = None
    account_holder_city: typing_extensions.Annotated[
        str, FieldMetadata(alias="accountHolderCity"), pydantic.Field(alias="accountHolderCity")
    ]
    account_holder_country: typing_extensions.Annotated[
        str, FieldMetadata(alias="accountHolderCountry"), pydantic.Field(alias="accountHolderCountry")
    ]
    account_holder_address1: typing_extensions.Annotated[
        str, FieldMetadata(alias="accountHolderAddress1"), pydantic.Field(alias="accountHolderAddress1")
    ]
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
        str, FieldMetadata(alias="accountHolderPostalCode"), pydantic.Field(alias="accountHolderPostalCode")
    ]
    aba_routing_number: typing_extensions.Annotated[
        str, FieldMetadata(alias="abaRoutingNumber"), pydantic.Field(alias="abaRoutingNumber")
    ]
    aba_account_number: typing_extensions.Annotated[
        str, FieldMetadata(alias="abaAccountNumber"), pydantic.Field(alias="abaAccountNumber")
    ]
    aba_country: typing_extensions.Annotated[str, FieldMetadata(alias="abaCountry"), pydantic.Field(alias="abaCountry")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
