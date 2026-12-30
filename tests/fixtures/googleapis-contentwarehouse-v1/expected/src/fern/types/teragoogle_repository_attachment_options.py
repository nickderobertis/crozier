

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .teragoogle_repository_attachment_options_compression import TeragoogleRepositoryAttachmentOptionsCompression


class TeragoogleRepositoryAttachmentOptions(UniversalBaseModel):
    """
    Compression type to be applied to section/attachment.
    """

    compression: typing.Optional[TeragoogleRepositoryAttachmentOptionsCompression] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
