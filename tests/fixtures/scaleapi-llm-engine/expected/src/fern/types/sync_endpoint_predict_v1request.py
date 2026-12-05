

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .callback_auth import CallbackAuth
from .request_schema import RequestSchema


class SyncEndpointPredictV1Request(UniversalBaseModel):
    url: typing.Optional[str] = None
    args: typing.Optional[RequestSchema] = None
    cloudpickle: typing.Optional[str] = None
    callback_url: typing.Optional[str] = None
    callback_auth: typing.Optional[CallbackAuth] = None
    return_pickled: typing.Optional[bool] = None
    destination_path: typing.Optional[str] = None
    timeout_seconds: typing.Optional[float] = None
    num_retries: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
