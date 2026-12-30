

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .classifier_porn_query_classifier_output_csai_classification import (
    ClassifierPornQueryClassifierOutputCsaiClassification,
)


class ClassifierPornQueryClassifierOutput(UniversalBaseModel):
    """
    Generic output for one vertical.
    """

    csai_classification: typing_extensions.Annotated[
        typing.Optional[ClassifierPornQueryClassifierOutputCsaiClassification],
        FieldMetadata(alias="csaiClassification"),
        pydantic.Field(alias="csaiClassification", description="This field is only filled for the CSAI vertical."),
    ] = None
    """
    This field is only filled for the CSAI vertical.
    """

    debug: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable debug information about the classification. This field is only set if output_debug is set in the classification input.
    """

    is_positive: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isPositive"),
        pydantic.Field(
            alias="isPositive",
            description="The bit that shows if this classifier outputs positive classification for the input query. Set by thresholding with a recommended threshold.",
        ),
    ] = None
    """
    The bit that shows if this classifier outputs positive classification for the input query. Set by thresholding with a recommended threshold.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    The score that the classifier assigned to the input query. This is filled by all verticals.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
