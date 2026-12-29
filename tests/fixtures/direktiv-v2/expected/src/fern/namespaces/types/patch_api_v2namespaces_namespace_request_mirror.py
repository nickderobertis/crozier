

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .patch_api_v2namespaces_namespace_request_mirror_auth_type import (
    PatchApiV2NamespacesNamespaceRequestMirrorAuthType,
)


class PatchApiV2NamespacesNamespaceRequestMirror(UniversalBaseModel):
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
        typing.Optional[PatchApiV2NamespacesNamespaceRequestMirrorAuthType],
        FieldMetadata(alias="authType"),
        pydantic.Field(alias="authType", description="this field indicated what kind of authentication is used"),
    ] = None
    """
    this field indicated what kind of authentication is used
    """

    auth_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="authToken"),
        pydantic.Field(alias="authToken", description="(optional) auth token used to clone git repo"),
    ] = None
    """
    (optional) auth token used to clone git repo
    """

    public_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="publicKey"),
        pydantic.Field(alias="publicKey", description="(optional) associated publish key ssh credential"),
    ] = None
    """
    (optional) associated publish key ssh credential
    """

    private_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="privateKey"),
        pydantic.Field(alias="privateKey", description="(optional) associated private key ssh credential"),
    ] = None
    """
    (optional) associated private key ssh credential
    """

    private_key_passphrase: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="privateKeyPassphrase"),
        pydantic.Field(
            alias="privateKeyPassphrase", description="(optional) associated private key passphrase ssh credential"
        ),
    ] = None
    """
    (optional) associated private key passphrase ssh credential
    """

    insecure: typing.Optional[bool] = pydantic.Field(default=None)
    """
    to ignore insecure ssl certificates
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
