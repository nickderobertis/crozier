

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .c_name_target import CNameTarget
from .domain_object import DomainObject


class Domain(UniversalBaseModel):
    object: DomainObject
    id: str
    name: str
    is_satellite: bool
    frontend_api_url: str
    accounts_portal_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Null for satellite domains.
    """

    proxy_url: typing.Optional[str] = None
    development_origin: str
    cname_targets: typing.Optional[typing.List[CNameTarget]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
