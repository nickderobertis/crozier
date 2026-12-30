

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_photo_overlay import SocialGraphApiProtoPhotoOverlay


class SocialGraphApiProtoDecorationOverlay(UniversalBaseModel):
    """
    Settings that control how a SIBS decoration overlay is displayed.
    """

    overlay: typing.Optional[SocialGraphApiProtoPhotoOverlay] = pydantic.Field(default=None)
    """
    Settings that describe how the decoration should be overlaid on the photo.
    """

    sibs_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sibsId"),
        pydantic.Field(alias="sibsId", description="SIBS ID of the decoration that is overlaid on the photo."),
    ] = None
    """
    SIBS ID of the decoration that is overlaid on the photo.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
