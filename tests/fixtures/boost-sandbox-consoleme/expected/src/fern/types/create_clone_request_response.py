

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .action_result import ActionResult


class CreateCloneRequestResponse(UniversalBaseModel):
    errors: typing.Optional[int] = None
    role_created: typing.Optional[bool] = None
    action_results: typing.Optional[typing.List[ActionResult]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
