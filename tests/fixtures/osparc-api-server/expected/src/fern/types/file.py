

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .e_tag import ETag


class File(UniversalBaseModel):
    """
    Represents a file stored on the server side i.e. a unique reference to a file in the cloud.
    """

    id: str = pydantic.Field()
    """
    Resource identifier
    """

    filename: str = pydantic.Field()
    """
    Name of the file with extension
    """

    content_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Guess of type content [EXPERIMENTAL]
    """

    checksum: typing.Optional[str] = pydantic.Field(default=None)
    """
    SHA256 hash of the file's content
    """

    e_tag: typing.Optional[ETag] = pydantic.Field(default=None)
    """
    S3 entity tag
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
