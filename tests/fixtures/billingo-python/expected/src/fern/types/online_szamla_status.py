

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .online_szamla_status_message import OnlineSzamlaStatusMessage


class OnlineSzamlaStatus(UniversalBaseModel):
    transaction_id: typing.Optional[str] = None
    status: typing.Optional[str] = None
    messages: typing.Optional[typing.List[OnlineSzamlaStatusMessage]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
