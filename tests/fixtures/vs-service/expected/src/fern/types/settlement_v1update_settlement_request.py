

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .settlement_v1update_settlement_request_update_attachment import (
    SettlementV1UpdateSettlementRequestUpdateAttachment,
)


class SettlementV1UpdateSettlementRequest(UniversalBaseModel):
    id: str
    name: str
    description: str
    attachments: typing.List[SettlementV1UpdateSettlementRequestUpdateAttachment]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
