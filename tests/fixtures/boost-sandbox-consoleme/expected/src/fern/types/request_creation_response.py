

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .action_result import ActionResult
from .extended_request_model import ExtendedRequestModel


class RequestCreationResponse(UniversalBaseModel):
    errors: typing.Optional[int] = None
    request_created: typing.Optional[bool] = None
    request_id: typing.Optional[str] = None
    request_url: typing.Optional[str] = None
    action_results: typing.Optional[typing.List[ActionResult]] = None
    extended_request: typing.Optional[ExtendedRequestModel] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
