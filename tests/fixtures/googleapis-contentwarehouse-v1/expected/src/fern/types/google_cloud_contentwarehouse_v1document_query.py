

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_cloud_contentwarehouse_v1custom_weights_metadata import GoogleCloudContentwarehouseV1CustomWeightsMetadata
from .google_cloud_contentwarehouse_v1file_type_filter import GoogleCloudContentwarehouseV1FileTypeFilter
from .google_cloud_contentwarehouse_v1property_filter import GoogleCloudContentwarehouseV1PropertyFilter
from .google_cloud_contentwarehouse_v1time_filter import GoogleCloudContentwarehouseV1TimeFilter


class GoogleCloudContentwarehouseV1DocumentQuery(UniversalBaseModel):
    custom_property_filter: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="customPropertyFilter"),
        pydantic.Field(
            alias="customPropertyFilter",
            description='This filter specifies a structured syntax to match against the [PropertyDefinition].is_filterable marked as `true`. The syntax for this expression is a subset of SQL syntax. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is a property name and the right of the operator is a number or a quoted string. You must escape backslash (\\\\) and quote (\\") characters. Supported functions are `LOWER([property_name])` to perform a case insensitive match and `EMPTY([property_name])` to filter on the existence of a key. Boolean expressions (AND/OR/NOT) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR NOT D) AND E"), a maximum of 100 comparisons or functions are allowed in the expression. The expression must be < 6000 bytes in length. Sample Query: `(LOWER(driving_license)="class \\"a\\"" OR EMPTY(driving_license)) AND driving_years > 10`',
        ),
    ] = None
    """
    This filter specifies a structured syntax to match against the [PropertyDefinition].is_filterable marked as `true`. The syntax for this expression is a subset of SQL syntax. Supported operators are: `=`, `!=`, `<`, `<=`, `>`, and `>=` where the left of the operator is a property name and the right of the operator is a number or a quoted string. You must escape backslash (\\\\) and quote (\\") characters. Supported functions are `LOWER([property_name])` to perform a case insensitive match and `EMPTY([property_name])` to filter on the existence of a key. Boolean expressions (AND/OR/NOT) are supported up to 3 levels of nesting (for example, "((A AND B AND C) OR NOT D) AND E"), a maximum of 100 comparisons or functions are allowed in the expression. The expression must be < 6000 bytes in length. Sample Query: `(LOWER(driving_license)="class \\"a\\"" OR EMPTY(driving_license)) AND driving_years > 10`
    """

    custom_weights_metadata: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1CustomWeightsMetadata],
        FieldMetadata(alias="customWeightsMetadata"),
        pydantic.Field(
            alias="customWeightsMetadata",
            description="To support the custom weighting across document schemas, customers need to provide the properties to be used to boost the ranking in the search request. For a search query with CustomWeightsMetadata specified, only the RetrievalImportance for the properties in the CustomWeightsMetadata will be honored.",
        ),
    ] = None
    """
    To support the custom weighting across document schemas, customers need to provide the properties to be used to boost the ranking in the search request. For a search query with CustomWeightsMetadata specified, only the RetrievalImportance for the properties in the CustomWeightsMetadata will be honored.
    """

    document_creator_filter: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="documentCreatorFilter"),
        pydantic.Field(
            alias="documentCreatorFilter",
            description="The exact creator(s) of the documents to search against. If a value isn't specified, documents within the search results are associated with any creator. If multiple values are specified, documents within the search results may be associated with any of the specified creators.",
        ),
    ] = None
    """
    The exact creator(s) of the documents to search against. If a value isn't specified, documents within the search results are associated with any creator. If multiple values are specified, documents within the search results may be associated with any of the specified creators.
    """

    document_name_filter: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="documentNameFilter"),
        pydantic.Field(
            alias="documentNameFilter",
            description="Search the documents in the list. Format: projects/{project_number}/locations/{location}/documents/{document_id}.",
        ),
    ] = None
    """
    Search the documents in the list. Format: projects/{project_number}/locations/{location}/documents/{document_id}.
    """

    document_schema_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="documentSchemaNames"),
        pydantic.Field(
            alias="documentSchemaNames",
            description="This filter specifies the exact document schema Document.document_schema_name of the documents to search against. If a value isn't specified, documents within the search results are associated with any schema. If multiple values are specified, documents within the search results may be associated with any of the specified schemas. At most 20 document schema names are allowed.",
        ),
    ] = None
    """
    This filter specifies the exact document schema Document.document_schema_name of the documents to search against. If a value isn't specified, documents within the search results are associated with any schema. If multiple values are specified, documents within the search results may be associated with any of the specified schemas. At most 20 document schema names are allowed.
    """

    file_type_filter: typing_extensions.Annotated[
        typing.Optional[GoogleCloudContentwarehouseV1FileTypeFilter],
        FieldMetadata(alias="fileTypeFilter"),
        pydantic.Field(
            alias="fileTypeFilter",
            description="This filter specifies the types of files to return: ALL, FOLDER, or FILE. If FOLDER or FILE is specified, then only either folders or files will be returned, respectively. If ALL is specified, both folders and files will be returned. If no value is specified, ALL files will be returned.",
        ),
    ] = None
    """
    This filter specifies the types of files to return: ALL, FOLDER, or FILE. If FOLDER or FILE is specified, then only either folders or files will be returned, respectively. If ALL is specified, both folders and files will be returned. If no value is specified, ALL files will be returned.
    """

    folder_name_filter: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="folderNameFilter"),
        pydantic.Field(
            alias="folderNameFilter",
            description="Search all the documents under this specified folder. Format: projects/{project_number}/locations/{location}/documents/{document_id}.",
        ),
    ] = None
    """
    Search all the documents under this specified folder. Format: projects/{project_number}/locations/{location}/documents/{document_id}.
    """

    is_nl_query: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isNlQuery"),
        pydantic.Field(
            alias="isNlQuery",
            description="Experimental, do not use. If the query is a natural language question. False by default. If true, then the question-answering feature will be used instead of search, and `result_count` in SearchDocumentsRequest must be set. In addition, all other input fields related to search (pagination, histograms, etc.) will be ignored.",
        ),
    ] = None
    """
    Experimental, do not use. If the query is a natural language question. False by default. If true, then the question-answering feature will be used instead of search, and `result_count` in SearchDocumentsRequest must be set. In addition, all other input fields related to search (pagination, histograms, etc.) will be ignored.
    """

    property_filter: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1PropertyFilter]],
        FieldMetadata(alias="propertyFilter"),
        pydantic.Field(
            alias="propertyFilter",
            description="This filter specifies a structured syntax to match against the PropertyDefinition.is_filterable marked as `true`. The relationship between the PropertyFilters is OR.",
        ),
    ] = None
    """
    This filter specifies a structured syntax to match against the PropertyDefinition.is_filterable marked as `true`. The relationship between the PropertyFilters is OR.
    """

    query: typing.Optional[str] = pydantic.Field(default=None)
    """
    The query string that matches against the full text of the document and the searchable properties. The query partially supports [Google AIP style syntax](https://google.aip.dev/160). Specifically, the query supports literals, logical operators, negation operators, comparison operators, and functions. Literals: A bare literal value (examples: "42", "Hugo") is a value to be matched against. It searches over the full text of the document and the searchable properties. Logical operators: "AND", "and", "OR", and "or" are binary logical operators (example: "engineer OR developer"). Negation operators: "NOT" and "!" are negation operators (example: "NOT software"). Comparison operators: support the binary comparison operators =, !=, <, >, <= and >= for string, numeric, enum, boolean. Also support like operator `~~` for string. It provides semantic search functionality by parsing, stemming and doing synonyms expansion against the input query. To specify a property in the query, the left hand side expression in the comparison must be the property ID including the parent. The right hand side must be literals. For example: "\\"projects/123/locations/us\\".property_a < 1" matches results whose "property_a" is less than 1 in project 123 and us location. The literals and comparison expression can be connected in a single query (example: "software engineer \\"projects/123/locations/us\\".salary > 100"). Functions: supported functions are `LOWER([property_name])` to perform a case insensitive match and `EMPTY([property_name])` to filter on the existence of a key. Support nested expressions connected using parenthesis and logical operators. The default logical operators is `AND` if there is no operators between expressions. The query can be used with other filters e.g. `time_filters` and `folder_name_filter`. They are connected with `AND` operator under the hood. The maximum number of allowed characters is 255.
    """

    query_context: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="queryContext"),
        pydantic.Field(
            alias="queryContext",
            description="For custom synonyms. Customers provide the synonyms based on context. One customer can provide multiple set of synonyms based on different context. The search query will be expanded based on the custom synonyms of the query context set. By default, no custom synonyms wll be applied if no query context is provided. It is not supported for CMEK compliant deployment.",
        ),
    ] = None
    """
    For custom synonyms. Customers provide the synonyms based on context. One customer can provide multiple set of synonyms based on different context. The search query will be expanded based on the custom synonyms of the query context set. By default, no custom synonyms wll be applied if no query context is provided. It is not supported for CMEK compliant deployment.
    """

    time_filters: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleCloudContentwarehouseV1TimeFilter]],
        FieldMetadata(alias="timeFilters"),
        pydantic.Field(
            alias="timeFilters",
            description="Documents created/updated within a range specified by this filter are searched against.",
        ),
    ] = None
    """
    Documents created/updated within a range specified by this filter are searched against.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
