

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PartnerClientPatchBody_Particulier(UniversalBaseModel):
    """
    Partial update of a partner-accessible client. At least one field is required.
    """

    client_type: typing_extensions.Annotated[
        typing.Literal["particulier"], FieldMetadata(alias="clientType"), pydantic.Field(alias="clientType")
    ] = "particulier"
    first_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName")
    ] = None
    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName")
    ] = None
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


class PartnerClientPatchBody_Professionnel(UniversalBaseModel):
    """
    Partial update of a partner-accessible client. At least one field is required.
    """

    client_type: typing_extensions.Annotated[
        typing.Literal["professionnel"], FieldMetadata(alias="clientType"), pydantic.Field(alias="clientType")
    ] = "professionnel"
    first_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName")
    ] = None
    last_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName")
    ] = None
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


PartnerClientPatchBody = typing_extensions.Annotated[
    typing.Union[PartnerClientPatchBody_Particulier, PartnerClientPatchBody_Professionnel],
    pydantic.Field(discriminator="client_type"),
]
