

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.admin_app import AdminApp
from ...types.admin_owner import AdminOwner


class LookupAppResponse(UniversalBaseModel):
    app: AdminApp
    listing_state: str
    open_reports: int
    owner: AdminOwner

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
