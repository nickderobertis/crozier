

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingLocalHotelType(UniversalBaseModel):
    """
    Hotel Type used by the hotels team to differentiate sub classes of accommodations. For any questions please contact hotel-search-quality@. Next ID: 48
    """

    all_inclusive_resort: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allInclusiveResort"),
        pydantic.Field(alias="allInclusiveResort", description="Basic accommodation types variations."),
    ] = None
    """
    Basic accommodation types variations.
    """

    beach_resort: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="beachResort"), pydantic.Field(alias="beachResort")
    ] = None
    bed_and_breakfast: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="bedAndBreakfast"), pydantic.Field(alias="bedAndBreakfast")
    ] = None
    boutique_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="boutiqueHotel"), pydantic.Field(alias="boutiqueHotel")
    ] = None
    business_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="businessHotel"), pydantic.Field(alias="businessHotel")
    ] = None
    cabin: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Other accommodation types.
    """

    campsite: typing.Optional[bool] = None
    capsule_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="capsuleHotel"), pydantic.Field(alias="capsuleHotel")
    ] = None
    casino_accommodation: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="casinoAccommodation"), pydantic.Field(alias="casinoAccommodation")
    ] = None
    castle_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="castleHotel"), pydantic.Field(alias="castleHotel")
    ] = None
    chalet: typing.Optional[bool] = None
    common_lodging_house: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="commonLodgingHouse"), pydantic.Field(alias="commonLodgingHouse")
    ] = None
    condo_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="condoHotel"), pydantic.Field(alias="condoHotel")
    ] = None
    convention_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="conventionHotel"), pydantic.Field(alias="conventionHotel")
    ] = None
    cottage: typing.Optional[bool] = None
    eco_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ecoHotel"), pydantic.Field(alias="ecoHotel")
    ] = None
    extended_stay_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="extendedStayHotel"), pydantic.Field(alias="extendedStayHotel")
    ] = None
    farmstay: typing.Optional[bool] = None
    gite: typing.Optional[bool] = None
    golf_resort: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="golfResort"), pydantic.Field(alias="golfResort")
    ] = None
    guest_ranch: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="guestRanch"), pydantic.Field(alias="guestRanch")
    ] = None
    guesthouse: typing.Optional[bool] = None
    hostel: typing.Optional[bool] = None
    hotel: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Basic accommodation types.
    """

    houseboat: typing.Optional[bool] = None
    inn: typing.Optional[bool] = None
    japanese_inn: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="japaneseInn"),
        pydantic.Field(alias="japaneseInn", description="Japanese accommodation types."),
    ] = None
    """
    Japanese accommodation types.
    """

    japanese_inn_with_hot_spring: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="japaneseInnWithHotSpring"),
        pydantic.Field(alias="japaneseInnWithHotSpring"),
    ] = None
    lodge: typing.Optional[bool] = None
    lodging: typing.Optional[bool] = None
    love_hotel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="loveHotel"), pydantic.Field(alias="loveHotel")
    ] = None
    motel: typing.Optional[bool] = None
    mountain_hut: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="mountainHut"), pydantic.Field(alias="mountainHut")
    ] = None
    other: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Any other lodging related type.
    """

    pension: typing.Optional[bool] = None
    resort: typing.Optional[bool] = None
    safari_lodge: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="safariLodge"), pydantic.Field(alias="safariLodge")
    ] = None
    seaside_resort: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="seasideResort"), pydantic.Field(alias="seasideResort")
    ] = None
    serviced_apartment: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="servicedApartment"), pydantic.Field(alias="servicedApartment")
    ] = None
    ski_resort: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="skiResort"), pydantic.Field(alias="skiResort")
    ] = None
    suite: typing.Optional[bool] = None
    vacation_apartment: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="vacationApartment"), pydantic.Field(alias="vacationApartment")
    ] = None
    vacation_house: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="vacationHouse"), pydantic.Field(alias="vacationHouse")
    ] = None
    vacation_rental: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="vacationRental"),
        pydantic.Field(alias="vacationRental", description="Vacation rental accommodation types."),
    ] = None
    """
    Vacation rental accommodation types.
    """

    villa: typing.Optional[bool] = None
    wellness_and_spa_accommodation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="wellnessAndSpaAccommodation"),
        pydantic.Field(alias="wellnessAndSpaAccommodation"),
    ] = None
    youth_hostel: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="youthHostel"), pydantic.Field(alias="youthHostel")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
