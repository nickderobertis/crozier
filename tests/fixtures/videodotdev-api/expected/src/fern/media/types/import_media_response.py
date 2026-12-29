

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...types.media_types import MediaTypes
from ...types.processing_status import ProcessingStatus
from ...types.source_media_url import SourceMediaUrl
from ...types.webhook import Webhook


class ImportMediaResponse(ProcessingStatus):
    media_id: str
    source_media_url: SourceMediaUrl
    type: MediaTypes
    webhook: typing.Optional[Webhook] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
