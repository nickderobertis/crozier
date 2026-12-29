

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .deposits_send_emails_response_data_results_item import DepositsSendEmailsResponseDataResultsItem


class DepositsSendEmailsResponseData(UniversalBaseModel):
    link: str = pydantic.Field()
    """
    Deposit completion URL sent to recipients
    """

    results: typing.List[DepositsSendEmailsResponseDataResultsItem] = pydantic.Field()
    """
    Per-recipient send outcome
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
