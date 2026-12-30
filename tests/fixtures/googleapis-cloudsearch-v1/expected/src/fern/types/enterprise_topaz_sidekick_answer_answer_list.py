

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_sidekick_answer_answer_list_labeled_answer import (
    EnterpriseTopazSidekickAnswerAnswerListLabeledAnswer,
)
from .enterprise_topaz_sidekick_answer_answer_list_type import EnterpriseTopazSidekickAnswerAnswerListType


class EnterpriseTopazSidekickAnswerAnswerList(UniversalBaseModel):
    """
    A list of answers represented as free text.
    """

    labeled_answer: typing_extensions.Annotated[
        typing.Optional[typing.List[EnterpriseTopazSidekickAnswerAnswerListLabeledAnswer]],
        FieldMetadata(alias="labeledAnswer"),
        pydantic.Field(alias="labeledAnswer", description="Answers that have a corresponding label."),
    ] = None
    """
    Answers that have a corresponding label.
    """

    type: typing.Optional[EnterpriseTopazSidekickAnswerAnswerListType] = pydantic.Field(default=None)
    """
    Answer type.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
