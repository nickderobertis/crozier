

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AppsPeopleOzExternalMergedpeopleapiPhotoPhotoStorageId(UniversalBaseModel):
    """
    Info necessary for looking up a photo in storage.
    """

    media_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mediaKey"),
        pydantic.Field(
            alias="mediaKey",
            description="For writes only, pass the media key that represents the image in photos backend. Note, this is not populated on reads.",
        ),
    ] = None
    """
    For writes only, pass the media key that represents the image in photos backend. Note, this is not populated on reads.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
