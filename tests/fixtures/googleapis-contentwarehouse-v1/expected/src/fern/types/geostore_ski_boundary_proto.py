

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_ski_boundary_proto_type import GeostoreSkiBoundaryProtoType


class GeostoreSkiBoundaryProto(UniversalBaseModel):
    """
    This protocol buffer holds attributes for features of TYPE_SKI_BOUNDARY.
    """

    type: typing.Optional[GeostoreSkiBoundaryProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
