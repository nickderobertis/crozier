

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .identity_provider_sync_run_item_status import IdentityProviderSyncRunItemStatus


class IdentityProviderSyncRunItem(UniversalBaseModel):
    job_id: typing.Optional[int] = None
    provider_id: str
    status: IdentityProviderSyncRunItemStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
