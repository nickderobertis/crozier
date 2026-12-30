

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .business_hours import BusinessHours
from .geostore_field_metadata_proto import GeostoreFieldMetadataProto


class GeostoreBusinessHoursProto(UniversalBaseModel):
    """
    A BusinessHoursProto stores a weekly schedule of opening hours for a business (represented as a BusinessHours message) together with other closely related information that is Geo-specific.
    """

    data: typing.Optional[BusinessHours] = pydantic.Field(default=None)
    """
    The actual hours represented by this BusinessHoursProto.
    """

    metadata: typing.Optional[GeostoreFieldMetadataProto] = pydantic.Field(default=None)
    """
    Field-level metadata for these hours.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
