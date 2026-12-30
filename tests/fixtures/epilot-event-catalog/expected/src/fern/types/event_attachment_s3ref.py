

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EventAttachmentS3Ref(UniversalBaseModel):
    """
    S3 reference for the file content
    """

    bucket: str = pydantic.Field()
    """
    S3 bucket name
    """

    key: str = pydantic.Field()
    """
    S3 object key
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
