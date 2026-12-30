

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_travel_good_sites_data_i18n import QualityTravelGoodSitesDataI18N
from .quality_travel_good_sites_data_signal import QualityTravelGoodSitesDataSignal
from .quality_travel_good_sites_data_type import QualityTravelGoodSitesDataType


class QualityTravelGoodSitesData(UniversalBaseModel):
    """
    Protocol message for data related to good travel sites. This data is stored as signals data in docjoins.
    """

    i18n: typing.Optional[typing.List[QualityTravelGoodSitesDataI18N]] = None
    is_aggr: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAggr"), pydantic.Field(alias="isAggr")
    ] = None
    is_attraction_official: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAttractionOfficial"), pydantic.Field(alias="isAttractionOfficial")
    ] = None
    is_entity: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isEntity"), pydantic.Field(alias="isEntity")
    ] = None
    is_hotel_official: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isHotelOfficial"), pydantic.Field(alias="isHotelOfficial")
    ] = None
    normalization_factor: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="normalizationFactor"),
        pydantic.Field(
            alias="normalizationFactor",
            description="Factor that determines how local anchor credit is scaled before being added to global anchors.",
        ),
    ] = None
    """
    Factor that determines how local anchor credit is scaled before being added to global anchors.
    """

    signal: typing.Optional[typing.List[QualityTravelGoodSitesDataSignal]] = None
    site: typing.Optional[str] = None
    total_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="totalScore"),
        pydantic.Field(alias="totalScore", description="Site quality score, which determines the site type."),
    ] = None
    """
    Site quality score, which determines the site type.
    """

    type: typing.Optional[QualityTravelGoodSitesDataType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
