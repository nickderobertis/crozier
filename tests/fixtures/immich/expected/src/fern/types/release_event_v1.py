

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .release_type import ReleaseType
from .server_version_response_dto import ServerVersionResponseDto


class ReleaseEventV1(UniversalBaseModel):
    checked_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="checkedAt"),
        pydantic.Field(
            alias="checkedAt", description="When the server last checked for a latest version. As an ISO timestamp"
        ),
    ]
    """
    When the server last checked for a latest version. As an ISO timestamp
    """

    is_available: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isAvailable"),
        pydantic.Field(alias="isAvailable", description="Whether a new version is available"),
    ]
    """
    Whether a new version is available
    """

    release_version: typing_extensions.Annotated[
        ServerVersionResponseDto, FieldMetadata(alias="releaseVersion"), pydantic.Field(alias="releaseVersion")
    ]
    server_version: typing_extensions.Annotated[
        ServerVersionResponseDto, FieldMetadata(alias="serverVersion"), pydantic.Field(alias="serverVersion")
    ]
    type: ReleaseType = pydantic.Field()
    """
    Release type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
