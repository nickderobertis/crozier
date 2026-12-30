

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .source_result_count import SourceResultCount


class ResultCounts(UniversalBaseModel):
    """
    Result count information
    """

    source_result_counts: typing_extensions.Annotated[
        typing.Optional[typing.List[SourceResultCount]],
        FieldMetadata(alias="sourceResultCounts"),
        pydantic.Field(
            alias="sourceResultCounts", description="Result count information for each source with results."
        ),
    ] = None
    """
    Result count information for each source with results.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
