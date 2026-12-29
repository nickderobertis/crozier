

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .cloud_account_model_environment import CloudAccountModelEnvironment
from .cloud_account_model_status import CloudAccountModelStatus
from .cloud_account_model_type import CloudAccountModelType


class CloudAccountModel(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    status: typing.Optional[CloudAccountModelStatus] = None
    type: typing.Optional[CloudAccountModelType] = None
    sync_enabled: typing.Optional[bool] = None
    sensitive: typing.Optional[bool] = None
    environment: typing.Optional[CloudAccountModelEnvironment] = None
    aliases: typing.Optional[typing.List[str]] = None
    email: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
