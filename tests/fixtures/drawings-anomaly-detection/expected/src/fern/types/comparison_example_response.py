

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ComparisonExampleResponse(UniversalBaseModel):
    """
    Response model for comparison examples.
    """

    age_years: float
    anomaly_score: float = pydantic.Field()
    """
    Anomaly score of the comparison example
    """

    drawing_id: int
    filename: str
    normalized_score: float = pydantic.Field()
    """
    Normalized anomaly score of the comparison example (0-100 scale: 0=no anomaly, 100=maximal anomaly)
    """

    similarity_score: float = pydantic.Field()
    """
    Similarity score to the analyzed drawing
    """

    subject: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
