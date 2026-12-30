

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment_pa import (
    PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa,
)
from .put_api_v2robot_capabilities_map_segment_edit_capability_request_split_segment_pb import (
    PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb,
)


class PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegment(UniversalBaseModel):
    """
    split_segment action
    """

    segment_id: typing.Optional[str] = None
    p_a: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPa],
        FieldMetadata(alias="pA"),
        pydantic.Field(alias="pA"),
    ] = None
    p_b: typing_extensions.Annotated[
        typing.Optional[PutApiV2RobotCapabilitiesMapSegmentEditCapabilityRequestSplitSegmentPb],
        FieldMetadata(alias="pB"),
        pydantic.Field(alias="pB"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
