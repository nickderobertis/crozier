

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IceCandidateInit(UniversalBaseModel):
    candidate: str = pydantic.Field()
    """
    ICE candidate string
    """

    sdp_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sdpMid"),
        pydantic.Field(alias="sdpMid", description="Media stream identification tag"),
    ] = None
    """
    Media stream identification tag
    """

    sdp_m_line_index: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sdpMLineIndex"),
        pydantic.Field(alias="sdpMLineIndex", description="Index of the media description"),
    ] = None
    """
    Index of the media description
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
