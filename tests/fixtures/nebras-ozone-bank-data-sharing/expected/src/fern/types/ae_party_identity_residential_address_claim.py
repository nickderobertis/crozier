

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_party_identity_residential_address_claim_address_type import AePartyIdentityResidentialAddressClaimAddressType
from .ae_postal_address_country_sub_division import AePostalAddressCountrySubDivision


class AePartyIdentityResidentialAddressClaim(UniversalBaseModel):
    address_type: typing_extensions.Annotated[
        typing.Optional[AePartyIdentityResidentialAddressClaimAddressType],
        FieldMetadata(alias="addressType"),
        pydantic.Field(alias="addressType", description="The type of address. Omitted if type not held."),
    ] = None
    """
    The type of address. Omitted if type not held.
    """

    address_line: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="addressLine"),
        pydantic.Field(
            alias="addressLine",
            description="Information that locates and identifies a specific address for a transaction entry, that is presented in free format text.",
        ),
    ]
    """
    Information that locates and identifies a specific address for a transaction entry, that is presented in free format text.
    """

    building_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buildingNumber"),
        pydantic.Field(
            alias="buildingNumber", description="The unit, apartment, or villa number within a building or community"
        ),
    ] = None
    """
    The unit, apartment, or villa number within a building or community
    """

    building_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="buildingName"),
        pydantic.Field(alias="buildingName", description="Name of the building or house."),
    ] = None
    """
    Name of the building or house.
    """

    floor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Floor or storey within a building.
    """

    street_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="streetName"),
        pydantic.Field(alias="streetName", description="The name of the street or road where the property is located."),
    ] = None
    """
    The name of the street or road where the property is located.
    """

    district_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="districtName"),
        pydantic.Field(
            alias="districtName", description="The district, community, or neighbourhood where the property is located."
        ),
    ] = None
    """
    The district, community, or neighbourhood where the property is located.
    """

    post_box: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postBox"),
        pydantic.Field(alias="postBox", description="The P.O. Box number assigned to the recipient for mail delivery."),
    ] = None
    """
    The P.O. Box number assigned to the recipient for mail delivery.
    """

    town_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="townName"),
        pydantic.Field(alias="townName", description="Name of a built-up area, such as a town or city."),
    ] = None
    """
    Name of a built-up area, such as a town or city.
    """

    country_sub_division: typing_extensions.Annotated[
        typing.Optional[AePostalAddressCountrySubDivision],
        FieldMetadata(alias="countrySubDivision"),
        pydantic.Field(
            alias="countrySubDivision",
            description="Country subdivision, such as state or province. This is the Emirate where the address is registered.",
        ),
    ] = None
    """
    Country subdivision, such as state or province. This is the Emirate where the address is registered.
    """

    country: str = pydantic.Field()
    """
    The country associated with the address, represented using the ISO 3166-1 alpha-2 country code.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
