

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DepositsSendEmailsResponseDataResultsItem(UniversalBaseModel):
    email: str = pydantic.Field()
    """
    Recipient address
    """

    success: bool = pydantic.Field()
    """
    Whether this recipient send succeeded
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
