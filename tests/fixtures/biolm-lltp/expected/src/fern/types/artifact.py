

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .checksum import Checksum
from .timestamp import Timestamp
from .uri import Uri


class Artifact(UniversalBaseModel):
    uri: Uri
    format: typing.Optional[str] = None
    signed_until: typing.Optional[Timestamp] = None
    checksum: typing.Optional[Checksum] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
