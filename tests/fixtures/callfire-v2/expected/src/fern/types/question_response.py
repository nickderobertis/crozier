

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class QuestionResponse(UniversalBaseModel):
    """
    Object represents the question and client's answer, used in cloud call center / IVR campaign
    """

    question: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text of a question
    """

    response: typing.Optional[str] = pydantic.Field(default=None)
    """
    Client's answer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
