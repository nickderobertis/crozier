

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .document_type import DocumentType
from .online_payment import OnlinePayment
from .round import Round


class DocumentSettings(UniversalBaseModel):
    mediated_service: typing.Optional[bool] = None
    without_financial_fulfillment: typing.Optional[bool] = None
    online_payment: typing.Optional[OnlinePayment] = None
    round: typing.Optional[Round] = None
    no_send_onlineszamla_by_user: typing.Optional[bool] = None
    order_number: typing.Optional[str] = None
    place_id: typing.Optional[int] = None
    instant_payment: typing.Optional[bool] = None
    selected_type: typing.Optional[DocumentType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
