

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .classifier_porn_query_classifier_output import ClassifierPornQueryClassifierOutput


class ClassifierPornQueryMultiLabelClassifierOutput(UniversalBaseModel):
    """
    Multi-label classification output. It contains the output for each vertical. The output for some verticals can be empty, in case that vertical is not supported by the classifier or if the set of verticals was restricted using MultiLabelClassifierInput.verticals.
    """

    csai: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    fringe: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    medical: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    minor: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    offensive: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    porn: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    spoof: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    violence: typing.Optional[ClassifierPornQueryClassifierOutput] = None
    vulgar: typing.Optional[ClassifierPornQueryClassifierOutput] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
