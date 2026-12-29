

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AgentDetail(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_email: typing.Optional[str] = None
    name: str
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    listing_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable description of what the agent does.
    """

    mini_description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human-readable brief description of what the agent does.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
