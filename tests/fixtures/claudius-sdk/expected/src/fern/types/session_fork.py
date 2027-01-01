

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SessionFork(UniversalBaseModel):
    from_session_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="fromSessionID"), pydantic.Field(alias="fromSessionID")
    ]
    from_message_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="fromMessageID"), pydantic.Field(alias="fromMessageID")
    ]
    sdk_fork_point: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="sdkForkPoint"), pydantic.Field(alias="sdkForkPoint")
    ] = None
    original_sdk_session_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalSdkSessionId"), pydantic.Field(alias="originalSdkSessionId")
    ] = None
    git_ref: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="gitRef"), pydantic.Field(alias="gitRef")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
