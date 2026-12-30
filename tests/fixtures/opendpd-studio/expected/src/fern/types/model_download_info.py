

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelDownloadInfo(UniversalBaseModel):
    available: bool
    download_url: typing.Optional[str] = None
    epoch: typing.Optional[int] = None
    final: bool
    sha256: typing.Optional[str] = None
    size_bytes: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
