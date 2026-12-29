

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .request_model_principal import RequestModelPrincipal
from .request_model_request_status import RequestModelRequestStatus


class RequestModel(UniversalBaseModel):
    id: typing.Optional[str] = None
    request_url: typing.Optional[str] = None
    principal: RequestModelPrincipal
    timestamp: dt.datetime
    justification: typing.Optional[str] = None
    requester_email: str
    approvers: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    list of approvers, derived from approvers of `resource`s in `changes`
    """

    request_status: RequestModelRequestStatus
    cross_account: typing.Optional[bool] = pydantic.Field(default=None)
    """
    if true, the request touches cross-account resources
    """

    arn_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    the principal arn's URL
    """

    admin_auto_approve: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
