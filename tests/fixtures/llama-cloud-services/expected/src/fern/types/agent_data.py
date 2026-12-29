

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AgentData(UniversalBaseModel):
    """
    API Result for a single agent data item
    """

    id: typing.Optional[str] = None
    deployment_name: str
    project_id: typing.Optional[str] = None
    collection: typing.Optional[str] = None
    data: typing.Dict[str, typing.Any]
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
