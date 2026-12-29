

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_repository_video_link_indexing_info import ImageRepositoryVideoLinkIndexingInfo


class ImageRepositoryVideoIndexingInfo(UniversalBaseModel):
    not_indexed_video_link: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageRepositoryVideoLinkIndexingInfo]],
        FieldMetadata(alias="notIndexedVideoLink"),
        pydantic.Field(alias="notIndexedVideoLink"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
