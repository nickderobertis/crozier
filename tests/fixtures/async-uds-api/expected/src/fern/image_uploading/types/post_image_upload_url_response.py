

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .post_image_upload_url_response_headers import PostImageUploadUrlResponseHeaders


class PostImageUploadUrlResponse(UniversalBaseModel):
    image_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageId"),
        pydantic.Field(alias="imageId", description="Image identifier. This value has to be attached to goods entity."),
    ] = None
    """
    Image identifier. This value has to be attached to goods entity.
    """

    headers: typing.Optional[PostImageUploadUrlResponseHeaders] = pydantic.Field(default=None)
    """
    Array of allowed content-types.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Presigned upload url.
    """

    method: typing.Optional[str] = pydantic.Field(default=None)
    """
    Http method name.
    """

    expires: typing.Optional[float] = pydantic.Field(default=None)
    """
    Expiration time in epoch milliseconds.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
