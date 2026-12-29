

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .web_response_data import WebResponseData
from .web_response_status import WebResponseStatus


class WebResponse(UniversalBaseModel):
    status: typing.Optional[WebResponseStatus] = None
    reason: typing.Optional[str] = None
    redirect_url: typing.Optional[str] = None
    status_code: typing.Optional[int] = None
    message: typing.Optional[str] = None
    errors: typing.Optional[typing.List[str]] = None
    count: typing.Optional[int] = None
    total: typing.Optional[int] = None
    page: typing.Optional[int] = None
    last_page: typing.Optional[int] = None
    data: typing.Optional[WebResponseData] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
