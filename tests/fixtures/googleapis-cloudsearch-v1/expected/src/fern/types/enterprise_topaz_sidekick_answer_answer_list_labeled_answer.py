

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnterpriseTopazSidekickAnswerAnswerListLabeledAnswer(UniversalBaseModel):
    """
    An answer with a corresponding label.
    """

    answer: typing.Optional[str] = pydantic.Field(default=None)
    """
    The free text answer.
    """

    label: typing.Optional[str] = pydantic.Field(default=None)
    """
    A localized label for the answer (e.g. "Cell phone" vs "Desk phone").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
