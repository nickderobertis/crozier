

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .experimental_title_generate_response_status import ExperimentalTitleGenerateResponseStatus


class ExperimentalTitleGenerateResponse(UniversalBaseModel):
    title: str
    status: ExperimentalTitleGenerateResponseStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
