

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .frontend_node_request_output import FrontendNodeRequestOutput


class PromptValidationResponse(UniversalBaseModel):
    input_variables: typing.List[typing.Any]
    frontend_node: typing.Optional[FrontendNodeRequestOutput] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
