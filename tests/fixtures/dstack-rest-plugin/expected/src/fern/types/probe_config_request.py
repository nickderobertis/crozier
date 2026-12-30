

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .http_header_spec_request import HttpHeaderSpecRequest
from .probe_config_request_interval import ProbeConfigRequestInterval
from .probe_config_request_method import ProbeConfigRequestMethod
from .probe_config_request_timeout import ProbeConfigRequestTimeout
from .probe_config_request_type import ProbeConfigRequestType


class ProbeConfigRequest(UniversalBaseModel):
    type: ProbeConfigRequestType = pydantic.Field()
    """
    The probe type. Must be `http`
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The URL to request. Defaults to `/`
    """

    method: typing.Optional[ProbeConfigRequestMethod] = pydantic.Field(default=None)
    """
    The HTTP method to use for the probe (e.g., `get`, `post`, etc.). Defaults to `get`
    """

    headers: typing.Optional[typing.List[HttpHeaderSpecRequest]] = pydantic.Field(default=None)
    """
    A list of HTTP headers to include in the request
    """

    body: typing.Optional[str] = pydantic.Field(default=None)
    """
    The HTTP request body to send with the probe
    """

    timeout: typing.Optional[ProbeConfigRequestTimeout] = pydantic.Field(default=None)
    """
    Maximum amount of time the HTTP request is allowed to take. Defaults to `10s`
    """

    interval: typing.Optional[ProbeConfigRequestInterval] = pydantic.Field(default=None)
    """
    Minimum amount of time between the end of one probe execution and the start of the next. Defaults to `15s`
    """

    ready_after: typing.Optional[int] = pydantic.Field(default=None)
    """
    The number of consecutive successful probe executions required for the replica to be considered ready. Used during rolling deployments. Defaults to `1`
    """

    until_ready: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, the probe will stop being executed as soon as it reaches the `ready_after` threshold of successful executions. Defaults to `false`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
