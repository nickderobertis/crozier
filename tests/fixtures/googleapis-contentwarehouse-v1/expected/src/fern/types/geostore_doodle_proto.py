

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_doodle_proto_type import GeostoreDoodleProtoType


class GeostoreDoodleProto(UniversalBaseModel):
    """
    This protocol buffer holds the doodle-specific attributes for features of type TYPE_DOODLE.
    """

    type: typing.Optional[GeostoreDoodleProtoType] = pydantic.Field(default=None)
    """
    The type of this feature -- see comments above.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
