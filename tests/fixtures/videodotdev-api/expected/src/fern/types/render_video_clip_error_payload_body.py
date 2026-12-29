

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .error_payload import ErrorPayload
from .render_id import RenderId


class RenderVideoClipErrorPayloadBody(ErrorPayload):
    render_id: typing.Optional[RenderId] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
