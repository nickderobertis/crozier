

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .import_media_error_payload_body import ImportMediaErrorPayloadBody
from .import_media_error_payload_event import ImportMediaErrorPayloadEvent


class ImportMediaErrorPayload(UniversalBaseModel):
    event: ImportMediaErrorPayloadEvent
    body: ImportMediaErrorPayloadBody

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
