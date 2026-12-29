

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VersionCheckStateResponseDto(UniversalBaseModel):
    checked_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="checkedAt"),
        pydantic.Field(alias="checkedAt", description="Last check timestamp"),
    ] = None
    """
    Last check timestamp
    """

    release_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="releaseVersion"),
        pydantic.Field(alias="releaseVersion", description="Release version"),
    ] = None
    """
    Release version
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
