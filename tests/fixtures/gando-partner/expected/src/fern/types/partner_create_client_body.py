

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PartnerCreateClientBody_Particulier(UniversalBaseModel):
    """
    Create a client on a linked rental operator account. Shape depends on `clientType`. Idempotent by email within the account.
    """

    client_type: typing_extensions.Annotated[
        typing.Literal["particulier"], FieldMetadata(alias="clientType"), pydantic.Field(alias="clientType")
    ] = "particulier"
    account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")
    ] = None
    first_name: typing_extensions.Annotated[str, FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName")]
    last_name: typing_extensions.Annotated[str, FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName")]
    email: str
    phone: typing.Optional[str] = None
    siren: typing.Optional[str] = None
    tva_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tvaNumber"), pydantic.Field(alias="tvaNumber")
    ] = None
    country: typing.Optional[str] = None
    street: typing.Optional[str] = None
    city: typing.Optional[str] = None
    postal_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode")
    ] = None
    company_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="companyName"), pydantic.Field(alias="companyName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class PartnerCreateClientBody_Professionnel(UniversalBaseModel):
    """
    Create a client on a linked rental operator account. Shape depends on `clientType`. Idempotent by email within the account.
    """

    client_type: typing_extensions.Annotated[
        typing.Literal["professionnel"], FieldMetadata(alias="clientType"), pydantic.Field(alias="clientType")
    ] = "professionnel"
    account_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId")
    ] = None
    first_name: typing_extensions.Annotated[str, FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName")]
    last_name: typing_extensions.Annotated[str, FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName")]
    email: str
    phone: typing.Optional[str] = None
    siren: typing.Optional[str] = None
    tva_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="tvaNumber"), pydantic.Field(alias="tvaNumber")
    ] = None
    country: typing.Optional[str] = None
    street: typing.Optional[str] = None
    city: typing.Optional[str] = None
    postal_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postalCode"), pydantic.Field(alias="postalCode")
    ] = None
    company_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="companyName"), pydantic.Field(alias="companyName")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


PartnerCreateClientBody = typing_extensions.Annotated[
    typing.Union[PartnerCreateClientBody_Particulier, PartnerCreateClientBody_Professionnel],
    pydantic.Field(discriminator="client_type"),
]
