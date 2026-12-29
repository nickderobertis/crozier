

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_embedded_content_link_info import IndexingEmbeddedContentLinkInfo


class IndexingEmbeddedContentEmbedderInfo(UniversalBaseModel):
    importance_as_embedder: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="importanceAsEmbedder"), pydantic.Field(alias="importanceAsEmbedder")
    ] = None
    link_info: typing_extensions.Annotated[
        typing.Optional[IndexingEmbeddedContentLinkInfo],
        FieldMetadata(alias="linkInfo"),
        pydantic.Field(alias="linkInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
