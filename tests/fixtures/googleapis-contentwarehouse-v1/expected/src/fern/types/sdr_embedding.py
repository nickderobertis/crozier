

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_rankembed_mustang_mustang_rank_embed_info import QualityRankembedMustangMustangRankEmbedInfo


class SdrEmbedding(UniversalBaseModel):
    compressed_embeddings: typing_extensions.Annotated[
        typing.Optional[QualityRankembedMustangMustangRankEmbedInfo],
        FieldMetadata(alias="compressedEmbeddings"),
        pydantic.Field(alias="compressedEmbeddings"),
    ] = None
    values: typing.Optional[typing.List[float]] = None
    version: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
