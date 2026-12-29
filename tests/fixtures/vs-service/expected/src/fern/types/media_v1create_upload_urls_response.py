

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .media_v1upload_target import MediaV1UploadTarget


class MediaV1CreateUploadUrlsResponse(UniversalBaseModel):
    targets: typing.Optional[typing.List[MediaV1UploadTarget]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
