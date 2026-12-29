

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1admin_list_pending_purchases_request_limit import DonateV1AdminListPendingPurchasesRequestLimit


class DonateV1AdminListPendingPurchasesRequest(UniversalBaseModel):
    limit: typing.Optional[DonateV1AdminListPendingPurchasesRequestLimit] = None
    page_token: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
