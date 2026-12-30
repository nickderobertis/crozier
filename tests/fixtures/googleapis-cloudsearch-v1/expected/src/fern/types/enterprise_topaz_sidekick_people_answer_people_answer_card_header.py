

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class EnterpriseTopazSidekickPeopleAnswerPeopleAnswerCardHeader(UniversalBaseModel):
    """
    Recommended header to display for the card.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The suggested title to display. This defaults to the user's query.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
