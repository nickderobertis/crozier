

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .donate_v1list_wallets_request_limit import DonateV1ListWalletsRequestLimit


class DonateV1ListWalletsRequest(UniversalBaseModel):
    page_token: typing.Optional[str] = None
    limit: typing.Optional[DonateV1ListWalletsRequestLimit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
