

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefCategoryAnnotationHitCatSource(UniversalBaseModel):
    """
    The HitCat page classifier. See go/hitcat2 If you use any HitCat score, please: 1. Add your use-case to go/hits-clients. 2. Subscribe to hits-users@ to receive general updates.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence of the category in the range [0.0, 1.0). If a page has the category "NBA" with high confidence we also expect it to have the "Basketball" with high confidence. Categories with a confidence lower than 0.05 are omitted. This can be interpreted as a confidence of 0, i.e. a strong signal that the category is not relevant for the page. For some categories this score is calibrated per-category to estimate the true precision. E.g., 70% of documents retrieved within the confidence range [0.7 - eps, 0.7 + eps] will be relevant when eps is close to 0.
    """

    cumulative_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="cumulativeConfidence"),
        pydantic.Field(
            alias="cumulativeConfidence",
            description="Calibrated cumulative confidence guaranteeing maxmial recall for a precision target. E.g., At least 90% of documents retrieved with cumulative_confidence >= 0.9 will be relevant. This score is always calibrated per-category to estimate the true cumulative precision and is not set for uncalibrated categories.",
        ),
    ] = None
    """
    Calibrated cumulative confidence guaranteeing maxmial recall for a precision target. E.g., At least 90% of documents retrieved with cumulative_confidence >= 0.9 will be relevant. This score is always calibrated per-category to estimate the true cumulative precision and is not set for uncalibrated categories.
    """

    experimental_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="experimentalConfidence"),
        pydantic.Field(
            alias="experimentalConfidence",
            description="Note: For testing the next version. May change at any time. Experimental confidence of the category in the range (0.0, 1.0).",
        ),
    ] = None
    """
    Note: For testing the next version. May change at any time. Experimental confidence of the category in the range (0.0, 1.0).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
