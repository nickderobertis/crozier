

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DataReference(UniversalBaseModel):
    """
    Reference to a dataset stored in an external system
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique identifier. If not provided, it will be generated automatically.
    """

    entity_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="entityId"),
        pydantic.Field(alias="entityId", description="HERE entity identifier (HRN format)"),
    ]
    """
    HERE entity identifier (HRN format)
    """

    is_patch: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="isPatch"),
        pydantic.Field(alias="isPatch", description="Indicates whether this reference represents a patch dataset"),
    ]
    """
    Indicates whether this reference represents a patch dataset
    """

    start_version: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="startVersion"),
        pydantic.Field(alias="startVersion", description="Starting version of data (optional)"),
    ] = None
    """
    Starting version of data (optional)
    """

    end_version: typing_extensions.Annotated[
        int, FieldMetadata(alias="endVersion"), pydantic.Field(alias="endVersion", description="Ending version of data")
    ]
    """
    Ending version of data
    """

    object_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="objectType"), pydantic.Field(alias="objectType", description="Type of stored objects")
    ]
    """
    Type of stored objects
    """

    content_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType", description="MIME type of stored content"),
    ]
    """
    MIME type of stored content
    """

    location: str = pydantic.Field()
    """
    Storage location URI
    """

    source_system: typing_extensions.Annotated[
        str, FieldMetadata(alias="sourceSystem"), pydantic.Field(alias="sourceSystem", description="Source system name")
    ]
    """
    Source system name
    """

    target_system: typing_extensions.Annotated[
        str, FieldMetadata(alias="targetSystem"), pydantic.Field(alias="targetSystem", description="Target system name")
    ]
    """
    Target system name
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
