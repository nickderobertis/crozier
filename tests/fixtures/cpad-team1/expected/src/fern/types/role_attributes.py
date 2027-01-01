

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RoleAttributes(UniversalBaseModel):
    name: typing.Optional[str] = None
    permissions_ids: typing.Optional[typing.List[str]] = None
    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    role's creation date
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    role's last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
