

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_biz_builder_reference_proto import GeostoreBizBuilderReferenceProto
from .geostore_establishment_proto_type import GeostoreEstablishmentProtoType
from .geostore_opening_hours_proto import GeostoreOpeningHoursProto
from .geostore_price_info_proto import GeostorePriceInfoProto
from .geostore_service_area_proto import GeostoreServiceAreaProto
from .geostore_telephone_proto import GeostoreTelephoneProto
from .geostore_time_schedule_proto import GeostoreTimeScheduleProto


class GeostoreEstablishmentProto(UniversalBaseModel):
    """
    This protocol buffer holds establishment-specific attributes for features of type TYPE_ESTABLISHMENT.
    """

    bizbuilder_reference: typing_extensions.Annotated[
        typing.Optional[GeostoreBizBuilderReferenceProto],
        FieldMetadata(alias="bizbuilderReference"),
        pydantic.Field(
            alias="bizbuilderReference",
            description="Reference to BizBuilder data for this establishment. The bizbuilder_reference field indicates that a feature is claimed in CBDB (with the canonical state in MapFacts). The bizbuilder_reference is different from the social_reference's claimed_gaia_id because some BizBuilder clients will not have +Pages. All claimed businesses should have a bizbuilder_reference.",
        ),
    ] = None
    """
    Reference to BizBuilder data for this establishment. The bizbuilder_reference field indicates that a feature is claimed in CBDB (with the canonical state in MapFacts). The bizbuilder_reference is different from the social_reference's claimed_gaia_id because some BizBuilder clients will not have +Pages. All claimed businesses should have a bizbuilder_reference.
    """

    hours: typing.Optional[GeostoreTimeScheduleProto] = pydantic.Field(default=None)
    """
    Regular opening hours for the establishment (weekly schedule).
    """

    opening_hours: typing_extensions.Annotated[
        typing.Optional[GeostoreOpeningHoursProto],
        FieldMetadata(alias="openingHours"),
        pydantic.Field(
            alias="openingHours",
            description="Opening hours for this establishment, including regular weekly hours and exceptional hours (e.g. on holidays). NOTE: in practice, only the exceptional hours are filled in this message. A schema migration for regular weekly hours was planned back in 2015 (see b/23105782) but was not completed and is (as of May 2018) not prioritized. Clients should continue getting regular opening hours from the `hours` field above. In openinghours.h there is a utility function `GetOpeningHoursFromFeature` that merges `EstablishmentProto.hours` into this proto.",
        ),
    ] = None
    """
    Opening hours for this establishment, including regular weekly hours and exceptional hours (e.g. on holidays). NOTE: in practice, only the exceptional hours are filled in this message. A schema migration for regular weekly hours was planned back in 2015 (see b/23105782) but was not completed and is (as of May 2018) not prioritized. Clients should continue getting regular opening hours from the `hours` field above. In openinghours.h there is a utility function `GetOpeningHoursFromFeature` that merges `EstablishmentProto.hours` into this proto.
    """

    price_info: typing_extensions.Annotated[
        typing.Optional[GeostorePriceInfoProto],
        FieldMetadata(alias="priceInfo"),
        pydantic.Field(
            alias="priceInfo", description="Pricing for products and services offered. Example: menus for restaurants."
        ),
    ] = None
    """
    Pricing for products and services offered. Example: menus for restaurants.
    """

    service_area: typing_extensions.Annotated[
        typing.Optional[GeostoreServiceAreaProto],
        FieldMetadata(alias="serviceArea"),
        pydantic.Field(alias="serviceArea"),
    ] = None
    telephone: typing.Optional[typing.List[GeostoreTelephoneProto]] = pydantic.Field(default=None)
    """
    Telephone number and related information.
    """

    type: typing.Optional[GeostoreEstablishmentProtoType] = pydantic.Field(default=None)
    """
    ** DEPRECATED ** This is deprecated in favor of the top-level (in FeatureProto) set of GConcepts. The type of establishment -- see comments above.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
