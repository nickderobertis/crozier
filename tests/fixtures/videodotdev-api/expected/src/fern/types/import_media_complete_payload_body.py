

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .import_media_complete_payload_body_status import ImportMediaCompletePayloadBodyStatus
from .media_media_info import MediaMediaInfo


class ImportMediaCompletePayloadBody(UniversalBaseModel):
    status: ImportMediaCompletePayloadBodyStatus
    media_info: typing.Optional[MediaMediaInfo] = None
    media_id: str = pydantic.Field()
    """
    Identifier for the media
    """

    media_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    video.dev hosted media url
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
