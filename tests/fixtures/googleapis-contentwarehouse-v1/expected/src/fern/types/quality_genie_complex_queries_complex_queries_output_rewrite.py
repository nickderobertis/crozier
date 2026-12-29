

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_genie_complex_queries_complex_queries_output_rewrite_entity import (
    QualityGenieComplexQueriesComplexQueriesOutputRewriteEntity,
)
from .quality_genie_complex_queries_complex_queries_output_rewrite_rewrite_type import (
    QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType,
)


class QualityGenieComplexQueriesComplexQueriesOutputRewrite(UniversalBaseModel):
    entities: typing.Optional[typing.List[QualityGenieComplexQueriesComplexQueriesOutputRewriteEntity]] = None
    rewrite_type: typing_extensions.Annotated[
        typing.Optional[QualityGenieComplexQueriesComplexQueriesOutputRewriteRewriteType],
        FieldMetadata(alias="rewriteType"),
        pydantic.Field(alias="rewriteType"),
    ] = None
    textual_rewrite: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="textualRewrite"), pydantic.Field(alias="textualRewrite")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
