

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SessionCreateResponseDto(UniversalBaseModel):
    app_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appVersion"),
        pydantic.Field(alias="appVersion", description="App version"),
    ] = None
    """
    App version
    """

    created_at: typing_extensions.Annotated[
        str, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt", description="Creation date")
    ]
    """
    Creation date
    """

    current: bool = pydantic.Field()
    """
    Is current session
    """

    device_os: typing_extensions.Annotated[
        str, FieldMetadata(alias="deviceOS"), pydantic.Field(alias="deviceOS", description="Device OS")
    ]
    """
    Device OS
    """

    device_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="deviceType"), pydantic.Field(alias="deviceType", description="Device type")
    ]
    """
    Device type
    """

    expires_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(alias="expiresAt", description="Expiration date"),
    ] = None
    """
    Expiration date
    """

    id: str = pydantic.Field()
    """
    Session ID
    """

    is_pending_sync_reset: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isPendingSyncReset"),
        pydantic.Field(alias="isPendingSyncReset", description="Is pending sync reset"),
    ]
    """
    Is pending sync reset
    """

    token: str = pydantic.Field()
    """
    Session token
    """

    updated_at: typing_extensions.Annotated[
        str, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt", description="Last update date")
    ]
    """
    Last update date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
