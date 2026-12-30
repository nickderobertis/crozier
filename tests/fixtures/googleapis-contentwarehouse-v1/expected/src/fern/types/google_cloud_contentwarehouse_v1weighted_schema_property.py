

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1WeightedSchemaProperty(UniversalBaseModel):
    """
    Specifies the schema property name.
    """

    document_schema_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentSchemaName"),
        pydantic.Field(alias="documentSchemaName", description="The document schema name."),
    ] = None
    """
    The document schema name.
    """

    property_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="propertyNames"),
        pydantic.Field(alias="propertyNames", description="The property definition names in the schema."),
    ] = None
    """
    The property definition names in the schema.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
