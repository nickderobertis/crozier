

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .image_repository_amarna_status_reason import ImageRepositoryAmarnaStatusReason
from .image_repository_amarna_status_status import ImageRepositoryAmarnaStatusStatus


class ImageRepositoryAmarnaStatus(UniversalBaseModel):
    """
    This message stores the status and reason why Amarna was unable to provide perdoc information for an image.
    """

    reason: typing.Optional[ImageRepositoryAmarnaStatusReason] = None
    status: typing.Optional[ImageRepositoryAmarnaStatusStatus] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
