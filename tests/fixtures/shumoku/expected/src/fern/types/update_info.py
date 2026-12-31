

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_info_status import UpdateInfoStatus


class UpdateInfo(UniversalBaseModel):
    status: UpdateInfoStatus
    current_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="currentVersion"), pydantic.Field(alias="currentVersion")
    ]
    latest_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="latestVersion"), pydantic.Field(alias="latestVersion")
    ] = None
    release_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="releaseUrl"), pydantic.Field(alias="releaseUrl")
    ] = None
    published_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="publishedAt"), pydantic.Field(alias="publishedAt")
    ] = None
    checked_at: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="checkedAt"), pydantic.Field(alias="checkedAt")
    ] = None
    error: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
