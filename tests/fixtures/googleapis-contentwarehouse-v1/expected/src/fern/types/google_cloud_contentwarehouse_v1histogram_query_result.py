

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1HistogramQueryResult(UniversalBaseModel):
    """
    Histogram result that matches HistogramQuery specified in searches.
    """

    histogram: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    A map from the values of the facet associated with distinct values to the number of matching entries with corresponding value. The key format is: * (for string histogram) string values stored in the field.
    """

    histogram_query: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="histogramQuery"),
        pydantic.Field(alias="histogramQuery", description="Requested histogram expression."),
    ] = None
    """
    Requested histogram expression.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
