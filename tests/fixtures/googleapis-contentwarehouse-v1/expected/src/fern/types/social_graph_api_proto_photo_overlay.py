

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_relative_position import SocialGraphApiProtoRelativePosition
from .social_graph_api_proto_relative_scale import SocialGraphApiProtoRelativeScale


class SocialGraphApiProtoPhotoOverlay(UniversalBaseModel):
    """
    Settings that control how a photo overlay is displayed.
    """

    relative_position: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoRelativePosition],
        FieldMetadata(alias="relativePosition"),
        pydantic.Field(
            alias="relativePosition", description="Top left position of the overlay relative to the user's avatar."
        ),
    ] = None
    """
    Top left position of the overlay relative to the user's avatar.
    """

    relative_scale: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoRelativeScale],
        FieldMetadata(alias="relativeScale"),
        pydantic.Field(alias="relativeScale", description="Scale of the overlay relative to the user's avatar."),
    ] = None
    """
    Scale of the overlay relative to the user's avatar.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
