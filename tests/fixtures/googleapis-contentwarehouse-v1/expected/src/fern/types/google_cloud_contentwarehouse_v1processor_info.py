

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1ProcessorInfo(UniversalBaseModel):
    """
    The DocAI processor information.
    """

    document_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="documentType"),
        pydantic.Field(
            alias="documentType", description="The processor will process the documents with this document type."
        ),
    ] = None
    """
    The processor will process the documents with this document type.
    """

    processor_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processorName"),
        pydantic.Field(
            alias="processorName",
            description="The processor resource name. Format is `projects/{project}/locations/{location}/processors/{processor}`, or `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}`",
        ),
    ] = None
    """
    The processor resource name. Format is `projects/{project}/locations/{location}/processors/{processor}`, or `projects/{project}/locations/{location}/processors/{processor}/processorVersions/{processorVersion}`
    """

    schema_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="schemaName"),
        pydantic.Field(
            alias="schemaName",
            description="The Document schema resource name. All documents processed by this processor will use this schema. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.",
        ),
    ] = None
    """
    The Document schema resource name. All documents processed by this processor will use this schema. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
