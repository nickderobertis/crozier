

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .card_failure_decline_code import CardFailureDeclineCode


class CardFailure(UniversalBaseModel):
    decline_code: typing.Optional[CardFailureDeclineCode] = None
    message: typing.Optional[str] = None
    network_code: typing.Optional[str] = pydantic.Field(default=None)
    """
    Raw response code from the card network
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
