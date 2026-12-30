

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_settings_environment import PublicSettingsEnvironment


class PublicSettings(UniversalBaseModel):
    environment: typing_extensions.Annotated[
        typing.Optional[PublicSettingsEnvironment],
        FieldMetadata(alias="ENVIRONMENT"),
        pydantic.Field(alias="ENVIRONMENT"),
    ] = None
    app_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="APP_VERSION"), pydantic.Field(alias="APP_VERSION")
    ] = None
    public_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PUBLIC_URL"), pydantic.Field(alias="PUBLIC_URL")
    ] = None
    google_client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="GOOGLE_CLIENT_ID"), pydantic.Field(alias="GOOGLE_CLIENT_ID")
    ] = None
    microsoft_client_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="MICROSOFT_CLIENT_ID"), pydantic.Field(alias="MICROSOFT_CLIENT_ID")
    ] = None
    max_upload_size_bytes: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="MAX_UPLOAD_SIZE_BYTES"),
        pydantic.Field(alias="MAX_UPLOAD_SIZE_BYTES"),
    ] = None
    mapbox_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="MAPBOX_TOKEN"), pydantic.Field(alias="MAPBOX_TOKEN")
    ] = None
    contact_email: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="CONTACT_EMAIL"), pydantic.Field(alias="CONTACT_EMAIL")
    ] = None
    github_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="GITHUB_URL"), pydantic.Field(alias="GITHUB_URL")
    ] = None
    author_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AUTHOR_NAME"), pydantic.Field(alias="AUTHOR_NAME")
    ] = None
    author_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="AUTHOR_URL"), pydantic.Field(alias="AUTHOR_URL")
    ] = None
    public_sentry_dsn: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="PUBLIC_SENTRY_DSN"), pydantic.Field(alias="PUBLIC_SENTRY_DSN")
    ] = None
    sentry_traces_sample_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="SENTRY_TRACES_SAMPLE_RATE"),
        pydantic.Field(alias="SENTRY_TRACES_SAMPLE_RATE"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
