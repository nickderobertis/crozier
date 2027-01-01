

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PublicSharePayload(UniversalBaseModel):
    password_required: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="passwordRequired"), pydantic.Field(alias="passwordRequired")
    ] = None
    resume_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resumeTitle"), pydantic.Field(alias="resumeTitle")
    ] = None
    document_title: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="documentTitle"), pydantic.Field(alias="documentTitle")
    ] = None
    expires_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")
    ] = None
    snapshot: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Only present once no password is required, or after successful verification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
