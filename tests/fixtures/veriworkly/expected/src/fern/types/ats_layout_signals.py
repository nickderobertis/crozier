

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AtsLayoutSignals(UniversalBaseModel):
    """
    Page geometry measured while parsing an uploaded document, for the format checks that text
    alone cannot answer. Returned by `POST /ats/extract` and accepted back by `/ats/check` and
    `/ats/analyze`. When it is omitted, the rules that depend on it are left out of the report
    entirely — neither passed nor failed — and out of the score's denominator.
    """

    column_ratio: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="columnRatio"),
        pydantic.Field(
            alias="columnRatio",
            description="Share of content lines split across a horizontal gutter — the signature of a two-column layout, sidebar, or floating text box, all of which extract in a scrambled reading order. Null when the document had too few content lines for the measurement to carry signal.",
        ),
    ] = None
    """
    Share of content lines split across a horizontal gutter — the signature of a two-column layout, sidebar, or floating text box, all of which extract in a scrambled reading order. Null when the document had too few content lines for the measurement to carry signal.
    """

    table_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="tableCount"),
        pydantic.Field(
            alias="tableCount",
            description="Number of ruled table grids found by tracing the page's vector drawing operators.",
        ),
    ]
    """
    Number of ruled table grids found by tracing the page's vector drawing operators.
    """

    page_count: typing_extensions.Annotated[int, FieldMetadata(alias="pageCount"), pydantic.Field(alias="pageCount")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
