

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .source import Source


class SourceResultCount(UniversalBaseModel):
    """
    Per source result count information.
    """

    has_more_results: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasMoreResults"),
        pydantic.Field(alias="hasMoreResults", description="Whether there are more search results for this source."),
    ] = None
    """
    Whether there are more search results for this source.
    """

    result_count_estimate: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resultCountEstimate"),
        pydantic.Field(alias="resultCountEstimate", description="The estimated result count for this source."),
    ] = None
    """
    The estimated result count for this source.
    """

    result_count_exact: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="resultCountExact"),
        pydantic.Field(alias="resultCountExact", description="The exact result count for this source."),
    ] = None
    """
    The exact result count for this source.
    """

    source: typing.Optional[Source] = pydantic.Field(default=None)
    """
    The source the result count information is associated with.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
