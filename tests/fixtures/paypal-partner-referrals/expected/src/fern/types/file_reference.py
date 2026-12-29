

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .date_time import DateTime


class FileReference(UniversalBaseModel):
    """
    The file reference. Can be a file in PayPal MediaServ, PayPal DMS, or another custom store.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The ID of the referenced file.
    """

    reference_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The reference URL for the file.
    """

    content_type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The [Internet Assigned Numbers Authority (IANA) media type of the file](https://www.iana.org/assignments/media-types/media-types.xhtml).
    """

    create_time: typing.Optional[DateTime] = pydantic.Field(default=None)
    """
    The date and time when the file was created, in [Internet date and time format](https://tools.ietf.org/html/rfc3339#section-5.6).
    """

    size: typing.Optional[str] = pydantic.Field(default=None)
    """
    The size of the file, in bytes.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
