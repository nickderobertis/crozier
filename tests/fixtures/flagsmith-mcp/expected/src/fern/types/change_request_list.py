

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ChangeRequestList(UniversalBaseModel):
    id: typing.Optional[int] = None
    created_at: typing.Optional[dt.datetime] = None
    updated_at: typing.Optional[dt.datetime] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    user: typing.Optional[int] = None
    committed_at: typing.Optional[dt.datetime] = None
    committed_by: typing.Optional[int] = None
    deleted_at: typing.Optional[dt.datetime] = None
    live_from: typing.Optional[dt.datetime] = None
    environment_feature_versions: typing.Optional[typing.List[str]] = None
    ignore_conflicts: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
