

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .subsonic_response_subsonic_response_error import SubsonicResponseSubsonicResponseError
from .subsonic_response_subsonic_response_status import SubsonicResponseSubsonicResponseStatus


class SubsonicResponseSubsonicResponse(UniversalBaseModel):
    status: SubsonicResponseSubsonicResponseStatus
    version: str
    type: str
    server_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="serverVersion"), pydantic.Field(alias="serverVersion")
    ]
    open_subsonic: typing_extensions.Annotated[
        bool, FieldMetadata(alias="openSubsonic"), pydantic.Field(alias="openSubsonic")
    ]
    error: typing.Optional[SubsonicResponseSubsonicResponseError] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
