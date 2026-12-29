

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .site_service_v1navigation import SiteServiceV1Navigation


class SiteServiceV1ListNavigationResponse(UniversalBaseModel):
    """
    回应 - 导航列表
    """

    items: typing.Optional[typing.List[SiteServiceV1Navigation]] = None
    total: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(SiteServiceV1ListNavigationResponse)
