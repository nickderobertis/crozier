

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .patch_api_v2namespaces_namespace_response_data_mirror_auth_type import (
    PatchApiV2NamespacesNamespaceResponseDataMirrorAuthType,
)


class PatchApiV2NamespacesNamespaceResponseDataMirror(UniversalBaseModel):
    """
    git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    url of the git repo
    """

    git_ref: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gitRef"),
        pydantic.Field(alias="gitRef", description="git branch name"),
    ] = None
    """
    git branch name
    """

    auth_type: typing_extensions.Annotated[
        typing.Optional[PatchApiV2NamespacesNamespaceResponseDataMirrorAuthType],
        FieldMetadata(alias="authType"),
        pydantic.Field(alias="authType", description="this field indicated what kind of authentication is used"),
    ] = None
    """
    this field indicated what kind of authentication is used
    """

    public_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicKey"),
        pydantic.Field(alias="publicKey", description="(optional) associated publish key ssh credential"),
    ] = None
    """
    (optional) associated publish key ssh credential
    """

    insecure: typing.Optional[bool] = pydantic.Field(default=None)
    """
    to ignore insecure ssl certificates
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="timestamp of creation date"),
    ] = None
    """
    timestamp of creation date
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="timestamp of last updating date"),
    ] = None
    """
    timestamp of last updating date
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
