

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .patch_api_v2namespaces_namespace_response_data_mirror import PatchApiV2NamespacesNamespaceResponseDataMirror


class PatchApiV2NamespacesNamespaceResponseData(UniversalBaseModel):
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    a unique string that represent name of the namespace
    """

    is_system_namespace: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSystemNamespace"),
        pydantic.Field(
            alias="isSystemNamespace",
            description="returns true only if this is a privileged namespace with special system-wide impacts.",
        ),
    ] = None
    """
    returns true only if this is a privileged namespace with special system-wide impacts.
    """

    mirror: typing.Optional[PatchApiV2NamespacesNamespaceResponseDataMirror] = pydantic.Field(default=None)
    """
    git mirror settings associated with the namespace (only with git mirrored namespace). Null value means this is a none mirrored (ordinary) namespace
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
