

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .upload_part_object import UploadPartObject


class UploadPart(UniversalBaseModel):
    """
    The upload Part represents a chunk of bytes we can add to an Upload object.
    """

    id: str = pydantic.Field()
    """
    The upload Part unique identifier, which can be referenced in API endpoints.
    """

    created_at: int = pydantic.Field()
    """
    The Unix timestamp (in seconds) for when the Part was created.
    """

    upload_id: str = pydantic.Field()
    """
    The ID of the Upload object that this Part was added to.
    """

    object: UploadPartObject = pydantic.Field()
    """
    The object type, which is always `upload.part`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
