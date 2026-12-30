

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PatchApiV2NamespacesNamespaceVariablesVariableIdResponseData(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    a unique string that represent id of the variable
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    enum value ("namespace-variable", "workflow-variable", "instance-variable")
    """

    reference: typing.Optional[str] = pydantic.Field(default=None)
    """
    a reference to the object the variable linked to
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    a unique name string of the variable (unique within the referenced object)
    """

    size: typing.Optional[float] = pydantic.Field(default=None)
    """
    data size (in bytes) of the variable's data
    """

    mime_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mimeType"),
        pydantic.Field(alias="mimeType", description="mime type of the variable's data"),
    ] = None
    """
    mime type of the variable's data
    """

    data: typing.Optional[str] = pydantic.Field(default=None)
    """
    base64 encoded string of the variable's data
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
