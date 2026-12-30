

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphApiProtoImageReference(UniversalBaseModel):
    """
    A reference to a photo in either Photos Backend or SGI storage. This message should be treated as an opaque blob to avoid a dependency on a specific storage backend. This version of ImageReference is visible outside of SGBE. Do not add fields that should not be exposed outside of Profile Service and Image Service.
    """

    content_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contentVersion"),
        pydantic.Field(
            alias="contentVersion",
            description="Identifies the most recent version of this photo. Use this as a FIFE param (ie -iv12) to prevent reads of a stale version.",
        ),
    ] = None
    """
    Identifies the most recent version of this photo. Use this as a FIFE param (ie -iv12) to prevent reads of a stale version.
    """

    media_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mediaId"),
        pydantic.Field(
            alias="mediaId",
            description="Unique identifier for the photo. For now, this will always be a Photos Backend media key.",
        ),
    ] = None
    """
    Unique identifier for the photo. For now, this will always be a Photos Backend media key.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
