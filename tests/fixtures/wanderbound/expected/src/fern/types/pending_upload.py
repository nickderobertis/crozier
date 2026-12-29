

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .pending_upload_status import PendingUploadStatus
from .trip_choice import TripChoice


class PendingUpload(UniversalBaseModel):
    upload_id: str
    status: PendingUploadStatus
    choices: typing.List[TripChoice]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
