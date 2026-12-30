

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnterpriseTopazSidekickGenericAnswerCard(UniversalBaseModel):
    answer: typing.Optional[str] = pydantic.Field(default=None)
    """
    The answer.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    Title or header of the card.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
