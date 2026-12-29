

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .import_media_complete_payload_body import ImportMediaCompletePayloadBody
from .import_media_complete_payload_event import ImportMediaCompletePayloadEvent


class ImportMediaCompletePayload(UniversalBaseModel):
    event: ImportMediaCompletePayloadEvent
    body: ImportMediaCompletePayloadBody

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
