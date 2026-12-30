

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1histogram_query_property_name_filter_y_axis import (
    GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilterYAxis,
)


class GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilter(UniversalBaseModel):
    document_schemas: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="documentSchemas"),
        pydantic.Field(
            alias="documentSchemas",
            description="This filter specifies the exact document schema(s) Document.document_schema_name to run histogram query against. It is optional. It will perform histogram for property names for all the document schemas if it is not set. At most 10 document schema names are allowed. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.",
        ),
    ] = None
    """
    This filter specifies the exact document schema(s) Document.document_schema_name to run histogram query against. It is optional. It will perform histogram for property names for all the document schemas if it is not set. At most 10 document schema names are allowed. Format: projects/{project_number}/locations/{location}/documentSchemas/{document_schema_id}.
    """

    property_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="propertyNames"),
        pydantic.Field(
            alias="propertyNames",
            description='It is optional. It will perform histogram for all the property names if it is not set. The properties need to be defined with the is_filterable flag set to true and the name of the property should be in the format: "schemaId.propertyName". The property needs to be defined in the schema. Example: the schema id is abc. Then the name of property for property MORTGAGE_TYPE will be "abc.MORTGAGE_TYPE".',
        ),
    ] = None
    """
    It is optional. It will perform histogram for all the property names if it is not set. The properties need to be defined with the is_filterable flag set to true and the name of the property should be in the format: "schemaId.propertyName". The property needs to be defined in the schema. Example: the schema id is abc. Then the name of property for property MORTGAGE_TYPE will be "abc.MORTGAGE_TYPE".
    """

    y_axis: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1HistogramQueryPropertyNameFilterYAxis],
        FieldMetadata(alias="yAxis"),
        pydantic.Field(
            alias="yAxis", description="By default, the y_axis is HISTOGRAM_YAXIS_DOCUMENT if this field is not set."
        ),
    ] = None
    """
    By default, the y_axis is HISTOGRAM_YAXIS_DOCUMENT if this field is not set.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
