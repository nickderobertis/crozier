

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.clip import Clip
from ...types.clip_webhook import ClipWebhook
from ...types.complete_status import CompleteStatus
from ...types.run_id import RunId


class GetAutoClipsResponse(CompleteStatus):
    run_id: RunId
    clips: typing.List[Clip]
    webhook: typing.Optional[ClipWebhook] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
