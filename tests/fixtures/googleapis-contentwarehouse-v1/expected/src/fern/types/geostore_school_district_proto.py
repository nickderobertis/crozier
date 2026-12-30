

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_school_district_proto_type import GeostoreSchoolDistrictProtoType


class GeostoreSchoolDistrictProto(UniversalBaseModel):
    """
    This protocol buffer holds school district specific attributes for features of TYPE_SCHOOL_DISTRICT.
    """

    type: typing.Optional[GeostoreSchoolDistrictProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
