

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .catalog_status import CatalogStatus


class ProviderCatalogStateResponse(UniversalBaseModel):
    status: CatalogStatus
    checked_at: dt.datetime
    revision: typing.Optional[str] = None
    expires_at: typing.Optional[dt.datetime] = None
    reason: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
