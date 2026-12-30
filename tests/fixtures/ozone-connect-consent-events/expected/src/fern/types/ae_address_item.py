

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_address_item_address_type import AeAddressItemAddressType
from .ae_address_item_country_sub_division import AeAddressItemCountrySubDivision


class AeAddressItem(UniversalBaseModel):
    """
    Address properties based on ISO 20022 `PostalAddress27` definition
    """

    address_type: typing_extensions.Annotated[
        AeAddressItemAddressType,
        FieldMetadata(alias="AddressType"),
        pydantic.Field(alias="AddressType", description="The type of address."),
    ]
    """
    The type of address.
    """

    address_line: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="AddressLine"),
        pydantic.Field(
            alias="AddressLine",
            description="Information that locates and identifies a specific address for a transaction entry, that is presented in free format text.",
        ),
    ]
    """
    Information that locates and identifies a specific address for a transaction entry, that is presented in free format text.
    """

    building_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BuildingNumber"),
        pydantic.Field(
            alias="BuildingNumber", description="The unit, apartment, or villa number within a building or community"
        ),
    ] = None
    """
    The unit, apartment, or villa number within a building or community
    """

    building_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BuildingName"),
        pydantic.Field(alias="BuildingName", description="Name of the building or house."),
    ] = None
    """
    Name of the building or house.
    """

    floor: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Floor"),
        pydantic.Field(alias="Floor", description="Floor or storey within a building."),
    ] = None
    """
    Floor or storey within a building.
    """

    street_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="StreetName"),
        pydantic.Field(alias="StreetName", description="The name of the street or road where the property is located."),
    ] = None
    """
    The name of the street or road where the property is located.
    """

    district_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DistrictName"),
        pydantic.Field(
            alias="DistrictName", description="The district, community, or neighbourhood where the property is located."
        ),
    ] = None
    """
    The district, community, or neighbourhood where the property is located.
    """

    post_box: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PostBox"),
        pydantic.Field(alias="PostBox", description="The P.O. Box number assigned to the recipient for mail delivery."),
    ] = None
    """
    The P.O. Box number assigned to the recipient for mail delivery.
    """

    town_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="TownName"),
        pydantic.Field(alias="TownName", description="Name of a built-up area, such as a town or city."),
    ] = None
    """
    Name of a built-up area, such as a town or city.
    """

    country_sub_division: typing_extensions.Annotated[
        typing.Optional[AeAddressItemCountrySubDivision],
        FieldMetadata(alias="CountrySubDivision"),
        pydantic.Field(
            alias="CountrySubDivision",
            description="Country subdivision, such as state or province. Where the address is in the UAE this is the Emirate where the address is registered.",
        ),
    ] = None
    """
    Country subdivision, such as state or province. Where the address is in the UAE this is the Emirate where the address is registered.
    """

    country: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="Country"),
        pydantic.Field(
            alias="Country",
            description="The country associated with the address, represented using the ISO 3166-1 alpha-2 country code.",
        ),
    ]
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
