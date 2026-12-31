

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .asset_asset_category import AssetAssetCategory
from .asset_property_type import AssetPropertyType
from .asset_vehicle_type import AssetVehicleType


class Asset(UniversalBaseModel):
    """
    An asset owned by the applicant or co-applicant.
    """

    asset_category: typing_extensions.Annotated[
        typing.Optional[AssetAssetCategory],
        FieldMetadata(alias="assetCategory"),
        pydantic.Field(alias="assetCategory", description="The category of asset"),
    ] = None
    """
    The category of asset
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Free text description of the asset
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    Estimated value of the asset
    """

    property_type: typing_extensions.Annotated[
        typing.Optional[AssetPropertyType],
        FieldMetadata(alias="propertyType"),
        pydantic.Field(alias="propertyType", description="Type of real estate property"),
    ] = None
    """
    Type of real estate property
    """

    purchase_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="purchaseYear"),
        pydantic.Field(
            alias="purchaseYear",
            description="Year the property was purchased (REAL_ESTATE only — the form asks for a year, not a full date, for property). Vehicles carry purchaseDate instead.",
        ),
    ] = None
    """
    Year the property was purchased (REAL_ESTATE only — the form asks for a year, not a full date, for property). Vehicles carry purchaseDate instead.
    """

    purchase_price: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="purchasePrice"),
        pydantic.Field(alias="purchasePrice", description="Price paid when the asset was purchased"),
    ] = None
    """
    Price paid when the asset was purchased
    """

    company_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="companyName"),
        pydantic.Field(alias="companyName", description="Name of the company asset"),
    ] = None
    """
    Name of the company asset
    """

    company_asset_sum: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="companyAssetSum"),
        pydantic.Field(alias="companyAssetSum", description="Total sum of the company's assets"),
    ] = None
    """
    Total sum of the company's assets
    """

    vehicle_type: typing_extensions.Annotated[
        typing.Optional[AssetVehicleType],
        FieldMetadata(alias="vehicleType"),
        pydantic.Field(alias="vehicleType", description="Type of vehicle"),
    ] = None
    """
    Type of vehicle
    """

    registration_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="registrationNumber"),
        pydantic.Field(alias="registrationNumber", description="Vehicle registration number"),
    ] = None
    """
    Vehicle registration number
    """

    purchase_date: typing_extensions.Annotated[
        typing.Optional[dt.date],
        FieldMetadata(alias="purchaseDate"),
        pydantic.Field(
            alias="purchaseDate",
            description="The date the vehicle was purchased (VEHICLE only — the form asks for a full date here). Property carries purchaseYear instead.",
        ),
    ] = None
    """
    The date the vehicle was purchased (VEHICLE only — the form asks for a full date here). Property carries purchaseYear instead.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
