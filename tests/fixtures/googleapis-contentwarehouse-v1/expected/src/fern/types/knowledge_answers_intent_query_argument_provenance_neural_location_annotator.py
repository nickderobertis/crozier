

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class KnowledgeAnswersIntentQueryArgumentProvenanceNeuralLocationAnnotator(UniversalBaseModel):
    """
    The value is used for CurrentQuery.annotator and PreviousQuery.annotator to indicate what annotator annotated the argument
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
