

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ClassificationResult(UniversalBaseModel):
    """
    Result of classifying a single file.
    """

    reasoning: str = pydantic.Field()
    """
    Step-by-step explanation of why this classification was chosen and the confidence score assigned
    """

    confidence: float = pydantic.Field()
    """
    Confidence score of the classification (0.0-1.0)
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The document type that best matches, or null if no match.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
