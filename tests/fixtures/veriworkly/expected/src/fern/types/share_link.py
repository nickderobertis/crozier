

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ShareLink(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userId"), pydantic.Field(alias="userId")
    ] = None
    document_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="documentId"), pydantic.Field(alias="documentId")
    ] = None
    slug: typing.Optional[str] = None
    token: typing.Optional[str] = pydantic.Field(default=None)
    """
    Same value as `slug` — the public path segment for this link.
    """

    username: typing.Optional[str] = None
    document_slug: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="documentSlug"), pydantic.Field(alias="documentSlug")
    ] = None
    public_path: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicPath"),
        pydantic.Field(
            alias="publicPath",
            description="Convenience path built from the owner's username and the link slug. Only returned by\n`POST /shares`, not by the list endpoint.",
        ),
    ] = None
    """
    Convenience path built from the owner's username and the link slug. Only returned by
    `POST /shares`, not by the list endpoint.
    """

    snapshot: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    The static content snapshot captured when the link was created.
    """

    has_password: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasPassword"),
        pydantic.Field(
            alias="hasPassword", description="The scrypt password hash itself is never returned in any API response."
        ),
    ] = None
    """
    The scrypt password hash itself is never returned in any API response.
    """

    expires_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")
    ] = None
    view_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="viewCount"), pydantic.Field(alias="viewCount")
    ] = None
    last_viewed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="lastViewedAt"), pydantic.Field(alias="lastViewedAt")
    ] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
