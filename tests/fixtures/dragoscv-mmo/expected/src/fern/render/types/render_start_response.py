

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.render_stage import RenderStage
from .render_start_response_format import RenderStartResponseFormat
from .render_start_response_mode import RenderStartResponseMode


class RenderStartResponse(UniversalBaseModel):
    id: str
    stage: RenderStage
    format: RenderStartResponseFormat
    mode: RenderStartResponseMode

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
