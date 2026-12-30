

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .subtitle_result_provider import SubtitleResultProvider


class SubtitleResult(UniversalBaseModel):
    provider: SubtitleResultProvider
    id: str
    language: str
    title: str
    release: typing.Optional[str] = None
    downloads: typing.Optional[int] = None
    download_token: typing_extensions.Annotated[
        str, FieldMetadata(alias="downloadToken"), pydantic.Field(alias="downloadToken")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
