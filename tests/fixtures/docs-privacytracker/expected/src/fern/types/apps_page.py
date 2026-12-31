

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .app import App
from .apps_page_meta import AppsPageMeta


class AppsPage(UniversalBaseModel):
    """
    Paginated envelope returned by `GET /api/apps` when `limit` is
    supplied. Added in the large-fleet pagination work; the bare-array
    form remains the default when `limit` is absent.
    """

    apps: typing.List[App]
    total: int = pydantic.Field()
    """
    Total tracked apps in the fleet (not just this page).
    """

    limit: int
    offset: int
    meta: typing.Optional[AppsPageMeta] = pydantic.Field(default=None)
    """
    Present only when `meta=grid` was requested. Per-app side-band
    maps keyed by app id, scoped to this page's apps — an absent key
    means "no data" (no badge / undecided / no pending changes / no
    device links).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
