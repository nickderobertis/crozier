

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_ski_lift_proto_type import GeostoreSkiLiftProtoType


class GeostoreSkiLiftProto(UniversalBaseModel):
    """
    This protocol buffer holds attributes for features of TYPE_SKI_LIFT.
    """

    type: typing.Optional[GeostoreSkiLiftProtoType] = pydantic.Field(default=None)
    """
    clang-format on
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
