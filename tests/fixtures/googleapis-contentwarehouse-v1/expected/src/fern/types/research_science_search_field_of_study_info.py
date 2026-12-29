

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .research_science_search_field_of_study_info_classification_source import (
    ResearchScienceSearchFieldOfStudyInfoClassificationSource,
)
from .research_science_search_field_of_study_info_is_above_threshold import (
    ResearchScienceSearchFieldOfStudyInfoIsAboveThreshold,
)
from .research_science_search_field_of_study_info_label import ResearchScienceSearchFieldOfStudyInfoLabel


class ResearchScienceSearchFieldOfStudyInfo(UniversalBaseModel):
    """
    Stores the classification info of each field of study label.
    """

    classification_source: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchFieldOfStudyInfoClassificationSource],
        FieldMetadata(alias="classificationSource"),
        pydantic.Field(
            alias="classificationSource",
            description="The classification source that determines the field of study label.",
        ),
    ] = None
    """
    The classification source that determines the field of study label.
    """

    is_above_threshold: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchFieldOfStudyInfoIsAboveThreshold],
        FieldMetadata(alias="isAboveThreshold"),
        pydantic.Field(
            alias="isAboveThreshold",
            description="If set to true, it means that the probability is at least the threshold value specified from the corresponding saved model config. Thresholds for different fields may be different.",
        ),
    ] = None
    """
    If set to true, it means that the probability is at least the threshold value specified from the corresponding saved model config. Thresholds for different fields may be different.
    """

    label: typing.Optional[ResearchScienceSearchFieldOfStudyInfoLabel] = pydantic.Field(default=None)
    """
    A label that represents the field of study.
    """

    probability: typing.Optional[float] = pydantic.Field(default=None)
    """
    A score between [0, 1] outputted from the classifier indicating the probability for being a YES instance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
