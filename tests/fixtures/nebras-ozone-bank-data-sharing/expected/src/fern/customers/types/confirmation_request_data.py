

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .confirmation_request_data_account import ConfirmationRequestDataAccount


class ConfirmationRequestData(UniversalBaseModel):
    """
    Primary data for the resource.
    """

    account: typing.Optional[ConfirmationRequestDataAccount] = pydantic.Field(default=None)
    """
    Account for which confirmation of payee details is required.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
