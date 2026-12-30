

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoSeiMessage(UniversalBaseModel):
    """
    This SEI message only takes the payload type and the sum of the payload sizes for all SEI messages of this type. More informations, such as timestamp, payload, may be added in the future.
    """

    count: typing.Optional[int] = pydantic.Field(default=None)
    """
    message count of each payloadtype
    """

    cumulative_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cumulativeSize"),
        pydantic.Field(
            alias="cumulativeSize",
            description="If the video stream has multiple SEI messages with the same payload type, this is the sum of all these payloads' sizes.",
        ),
    ] = None
    """
    If the video stream has multiple SEI messages with the same payload type, this is the sum of all these payloads' sizes.
    """

    payloadtype: typing.Optional[int] = pydantic.Field(default=None)
    """
    use int type in case there are payload types that are not included in the SEIPayloadType enum below. The enum can be used for lookup
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
