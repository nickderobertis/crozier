

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1CloudAiDocumentOption(UniversalBaseModel):
    """
    Request Option for processing Cloud AI Document in CW Document.
    """

    customized_entities_properties_conversions: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="customizedEntitiesPropertiesConversions"),
        pydantic.Field(
            alias="customizedEntitiesPropertiesConversions",
            description="If set, only selected entities will be converted to properties.",
        ),
    ] = None
    """
    If set, only selected entities will be converted to properties.
    """

    enable_entities_conversions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableEntitiesConversions"),
        pydantic.Field(
            alias="enableEntitiesConversions", description="Whether to convert all the entities to properties."
        ),
    ] = None
    """
    Whether to convert all the entities to properties.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
