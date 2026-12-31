

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserSummary(UniversalBaseModel):
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    email: typing.Optional[str] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    email_verified: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="emailVerified"), pydantic.Field(alias="emailVerified")
    ] = None
    auto_sync_enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="autoSyncEnabled"), pydantic.Field(alias="autoSyncEnabled")
    ] = None
    share_resume_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="shareResumeCount"),
        pydantic.Field(alias="shareResumeCount", description="Number of ShareLink records owned by the user."),
    ] = None
    """
    Number of ShareLink records owned by the user.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
