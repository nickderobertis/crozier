

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .viewer import Viewer


class OrganizationResponse(UniversalBaseModel):
    id: str
    name: str
    email_domain: typing.Optional[str] = None
    departments_enabled: typing.Optional[bool] = None
    zero_data_retention_enabled: typing.Optional[bool] = None
    alert_threshold_pct: typing.Optional[int] = None
    mcp_servers_configured: typing.Optional[int] = None
    viewer: Viewer
    surfaces: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
