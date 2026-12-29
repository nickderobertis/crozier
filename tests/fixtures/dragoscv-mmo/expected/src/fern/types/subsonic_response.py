

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .subsonic_response_subsonic_response import SubsonicResponseSubsonicResponse


class SubsonicResponse(UniversalBaseModel):
    subsonic_response: typing_extensions.Annotated[
        SubsonicResponseSubsonicResponse,
        FieldMetadata(alias="subsonic-response"),
        pydantic.Field(alias="subsonic-response"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
