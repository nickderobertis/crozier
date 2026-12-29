

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .computer_use import ComputerUse
from .enterprise_web_search import EnterpriseWebSearch
from .file_search import FileSearch
from .function_declaration import FunctionDeclaration
from .google_maps import GoogleMaps
from .google_search import GoogleSearch
from .google_search_retrieval import GoogleSearchRetrieval
from .mcp_server import McpServer
from .retrieval import Retrieval
from .tool_code_execution import ToolCodeExecution
from .tool_exa_ai_search import ToolExaAiSearch
from .tool_parallel_ai_search import ToolParallelAiSearch
from .url_context import UrlContext


class Tool(UniversalBaseModel):
    """
    Tool details of a tool that the model may use to generate a response.
    """

    retrieval: typing.Optional[Retrieval] = pydantic.Field(default=None)
    """
    Optional. Retrieval tool type. System will always execute the provided retrieval tool(s) to get external knowledge to answer the prompt. Retrieval results are presented to the model for generation. This field is not supported in Gemini API.
    """

    computer_use: typing_extensions.Annotated[
        typing.Optional[ComputerUse],
        FieldMetadata(alias="computerUse"),
        pydantic.Field(
            alias="computerUse",
            description="Optional. Tool to support the model interacting directly with the computer. If enabled, it automatically populates computer-use specific Function Declarations.",
        ),
    ] = None
    """
    Optional. Tool to support the model interacting directly with the computer. If enabled, it automatically populates computer-use specific Function Declarations.
    """

    file_search: typing_extensions.Annotated[
        typing.Optional[FileSearch],
        FieldMetadata(alias="fileSearch"),
        pydantic.Field(
            alias="fileSearch",
            description="Optional. FileSearch tool type. Tool to retrieve knowledge from Semantic Retrieval corpora. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. FileSearch tool type. Tool to retrieve knowledge from Semantic Retrieval corpora. This field is not supported in Vertex AI.
    """

    google_search: typing_extensions.Annotated[
        typing.Optional[GoogleSearch],
        FieldMetadata(alias="googleSearch"),
        pydantic.Field(
            alias="googleSearch",
            description="Optional. GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google.",
        ),
    ] = None
    """
    Optional. GoogleSearch tool type. Tool to support Google Search in Model. Powered by Google.
    """

    google_maps: typing_extensions.Annotated[
        typing.Optional[GoogleMaps],
        FieldMetadata(alias="googleMaps"),
        pydantic.Field(
            alias="googleMaps",
            description="Optional. Tool that allows grounding the model's response with\n      geospatial context related to the user's query.",
        ),
    ] = None
    """
    Optional. Tool that allows grounding the model's response with
          geospatial context related to the user's query.
    """

    code_execution: typing_extensions.Annotated[
        typing.Optional[ToolCodeExecution],
        FieldMetadata(alias="codeExecution"),
        pydantic.Field(
            alias="codeExecution",
            description="Optional. CodeExecution tool type. Enables the model to execute code as part of generation.",
        ),
    ] = None
    """
    Optional. CodeExecution tool type. Enables the model to execute code as part of generation.
    """

    enterprise_web_search: typing_extensions.Annotated[
        typing.Optional[EnterpriseWebSearch],
        FieldMetadata(alias="enterpriseWebSearch"),
        pydantic.Field(
            alias="enterpriseWebSearch",
            description="Optional. Tool to support searching public web data, powered by Vertex AI Search and Sec4 compliance. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. Tool to support searching public web data, powered by Vertex AI Search and Sec4 compliance. This field is not supported in Gemini API.
    """

    function_declarations: typing_extensions.Annotated[
        typing.Optional[typing.List[FunctionDeclaration]],
        FieldMetadata(alias="functionDeclarations"),
        pydantic.Field(
            alias="functionDeclarations",
            description="Optional. Function tool type. One or more function declarations to be passed to the model along with the current user query. Model may decide to call a subset of these functions by populating FunctionCall in the response. User should provide a FunctionResponse for each function call in the next turn. Based on the function responses, Model will generate the final response back to the user. Maximum 512 function declarations can be provided.",
        ),
    ] = None
    """
    Optional. Function tool type. One or more function declarations to be passed to the model along with the current user query. Model may decide to call a subset of these functions by populating FunctionCall in the response. User should provide a FunctionResponse for each function call in the next turn. Based on the function responses, Model will generate the final response back to the user. Maximum 512 function declarations can be provided.
    """

    google_search_retrieval: typing_extensions.Annotated[
        typing.Optional[GoogleSearchRetrieval],
        FieldMetadata(alias="googleSearchRetrieval"),
        pydantic.Field(
            alias="googleSearchRetrieval",
            description="Optional. Specialized retrieval tool that is powered by Google Search.",
        ),
    ] = None
    """
    Optional. Specialized retrieval tool that is powered by Google Search.
    """

    parallel_ai_search: typing_extensions.Annotated[
        typing.Optional[ToolParallelAiSearch],
        FieldMetadata(alias="parallelAiSearch"),
        pydantic.Field(
            alias="parallelAiSearch",
            description="Optional. If specified, Vertex AI will use Parallel.ai to search for information to answer user queries. The search results will be grounded on Parallel.ai and presented to the model for response generation. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. If specified, Vertex AI will use Parallel.ai to search for information to answer user queries. The search results will be grounded on Parallel.ai and presented to the model for response generation. This field is not supported in Gemini API.
    """

    url_context: typing_extensions.Annotated[
        typing.Optional[UrlContext],
        FieldMetadata(alias="urlContext"),
        pydantic.Field(alias="urlContext", description="Optional. Tool to support URL context retrieval."),
    ] = None
    """
    Optional. Tool to support URL context retrieval.
    """

    mcp_servers: typing_extensions.Annotated[
        typing.Optional[typing.List[McpServer]],
        FieldMetadata(alias="mcpServers"),
        pydantic.Field(
            alias="mcpServers",
            description="Optional. MCP Servers to connect to. This field is not supported in Vertex AI.",
        ),
    ] = None
    """
    Optional. MCP Servers to connect to. This field is not supported in Vertex AI.
    """

    exa_ai_search: typing_extensions.Annotated[
        typing.Optional[ToolExaAiSearch],
        FieldMetadata(alias="exaAiSearch"),
        pydantic.Field(
            alias="exaAiSearch",
            description="Optional. Uses Exa.ai to search for information to answer user queries. The search results will be grounded on Exa.ai and presented to the model for response generation. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    Optional. Uses Exa.ai to search for information to answer user queries. The search results will be grounded on Exa.ai and presented to the model for response generation. This field is not supported in Gemini API.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Tool)
