

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .vault_wrapped_response_wrap_info import VaultWrappedResponseWrapInfo


class VaultWrappedResponse(UniversalBaseModel):
    request_id: str
    lease_id: typing.Optional[str] = None
    renewable: typing.Optional[bool] = None
    lease_duration: typing.Optional[int] = None
    data: typing.Optional[typing.Dict[str, typing.Any]] = None
    wrap_info: VaultWrappedResponseWrapInfo
    warnings: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    A list of warnings, e.g. ignored parameters
    """

    auth: typing.Optional[typing.Dict[str, typing.Any]] = None
    mount_type: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
