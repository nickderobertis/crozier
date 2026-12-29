

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Media(UniversalBaseModel):
    """
    Represents a media file which can be added to a text message
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="accountId"), pydantic.Field(alias="accountId", description="~")
    ] = None
    """
    ~
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a media file
    """

    length_in_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lengthInBytes"),
        pydantic.Field(alias="lengthInBytes", description="A size of a media file in bytes"),
    ] = None
    """
    A size of a media file in bytes
    """

    media_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mediaType"),
        pydantic.Field(
            alias="mediaType",
            description="A MIME type of media file, ex: image/jpeg, image/png, video/mp4, audio/mp3, etc",
        ),
    ] = None
    """
    A MIME type of media file, ex: image/jpeg, image/png, video/mp4, audio/mp3, etc
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a media file
    """

    public_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicUrl"),
        pydantic.Field(alias="publicUrl", description="A public URL of a media file"),
    ] = None
    """
    A public URL of a media file
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
