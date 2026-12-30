

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1PropertyDefinitionSchemaSource(UniversalBaseModel):
    """
    The schema source information.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The schema name in the source.
    """

    processor_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processorType"),
        pydantic.Field(alias="processorType", description="The Doc AI processor type name."),
    ] = None
    """
    The Doc AI processor type name.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
