

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .geostore_feature_id_proto import GeostoreFeatureIdProto


class GeostoreInternalSegmentProtoLaneConnectionReference(UniversalBaseModel):
    """
    Specifies a single outgoing lane connection.
    """

    from_lane_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="fromLaneNumber"),
        pydantic.Field(alias="fromLaneNumber", description="The lane number on this segment."),
    ] = None
    """
    The lane number on this segment.
    """

    segment: typing.Optional[GeostoreFeatureIdProto] = pydantic.Field(default=None)
    """
    This reference to the other segment is weak, since strong would blow up bounds of all segments.
    """

    to_lane_number: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="toLaneNumber"),
        pydantic.Field(alias="toLaneNumber", description="This is the lane number on the target segment."),
    ] = None
    """
    This is the lane number on the target segment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
