

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1qa_result_highlight import GoogleCloudContentwarehouseV1QaResultHighlight


class GoogleCloudContentwarehouseV1QaResult(UniversalBaseModel):
    """
    Additional result info for the question-answering feature.
    """

    confidence_score: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="confidenceScore"),
        pydantic.Field(
            alias="confidenceScore",
            description="The calibrated confidence score for this document, in the range [0., 1.]. This represents the confidence level for whether the returned document and snippet answers the user's query.",
        ),
    ] = None
    """
    The calibrated confidence score for this document, in the range [0., 1.]. This represents the confidence level for whether the returned document and snippet answers the user's query.
    """

    highlights: typing.Optional[typing.List[GoogleCloudContentwarehouseV1QaResultHighlight]] = pydantic.Field(
        default=None
    )
    """
    Highlighted sections in the snippet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
