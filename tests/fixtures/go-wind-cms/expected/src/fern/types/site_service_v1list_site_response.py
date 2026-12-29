

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .site_service_v1site import SiteServiceV1Site


class SiteServiceV1ListSiteResponse(UniversalBaseModel):
    """
    回应 - 站点列表
    """

    items: typing.Optional[typing.List[SiteServiceV1Site]] = None
    total: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
