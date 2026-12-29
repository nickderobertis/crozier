

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_business_hours_proto import GeostoreBusinessHoursProto
from .geostore_exceptional_hours_proto import GeostoreExceptionalHoursProto


class GeostoreOpeningHoursProto(UniversalBaseModel):
    """
    Message to represent opening hours including regular weekly hours and a set of exceptions.
    """

    exception: typing.Optional[typing.List[GeostoreExceptionalHoursProto]] = pydantic.Field(default=None)
    """
    Date delimited exceptions to the typical recurring opening hours. May only be present if regular weekly hours are also specified.
    """

    regular_hours: typing_extensions.Annotated[
        typing.Optional[GeostoreBusinessHoursProto],
        FieldMetadata(alias="regularHours"),
        pydantic.Field(
            alias="regularHours",
            description="Typical recurring opening hours, expressed as a weekly schedule. NOTE: this field was introduced to have a more client-friendly format for representing weekly hours but, as of November 2018, it's not used for the main opening hours of TYPE_ESTABLISHMENT features (instead, the data is stored in the `EstablishmentProto.hours` field, see b/23105782 tracking the possible schema migration). It is however used in other contexts where `OpeningHoursProto` appears in the Geo Schema. In openinghours.h there is a utility function `GetOpeningHoursFromFeature` that merges `EstablishmentProto.hours` into this proto.",
        ),
    ] = None
    """
    Typical recurring opening hours, expressed as a weekly schedule. NOTE: this field was introduced to have a more client-friendly format for representing weekly hours but, as of November 2018, it's not used for the main opening hours of TYPE_ESTABLISHMENT features (instead, the data is stored in the `EstablishmentProto.hours` field, see b/23105782 tracking the possible schema migration). It is however used in other contexts where `OpeningHoursProto` appears in the Geo Schema. In openinghours.h there is a utility function `GetOpeningHoursFromFeature` that merges `EstablishmentProto.hours` into this proto.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
