

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AdminTaskEmbeddingStats(UniversalBaseModel):
    total: int
    with_embeddings: typing_extensions.Annotated[
        int, FieldMetadata(alias="withEmbeddings"), pydantic.Field(alias="withEmbeddings")
    ]
    without_embeddings: typing_extensions.Annotated[
        int, FieldMetadata(alias="withoutEmbeddings"), pydantic.Field(alias="withoutEmbeddings")
    ]
    percentage_complete: typing_extensions.Annotated[
        float, FieldMetadata(alias="percentageComplete"), pydantic.Field(alias="percentageComplete")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
