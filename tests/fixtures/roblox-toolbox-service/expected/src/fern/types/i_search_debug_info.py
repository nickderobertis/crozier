

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .i_search_debug_info_additional_impl_data import ISearchDebugInfoAdditionalImplData
from .i_search_debug_info_library_query_options import ISearchDebugInfoLibraryQueryOptions


class ISearchDebugInfo(UniversalBaseModel):
    library_query_options: typing_extensions.Annotated[
        typing.Optional[ISearchDebugInfoLibraryQueryOptions],
        FieldMetadata(alias="libraryQueryOptions"),
        pydantic.Field(alias="libraryQueryOptions", description="Class passed to ToolboxItemStore when querying"),
    ] = None
    """
    Class passed to ToolboxItemStore when querying
    """

    serialized_ccs_search_response_debug_info: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="serializedCcsSearchResponseDebugInfo"),
        pydantic.Field(alias="serializedCcsSearchResponseDebugInfo"),
    ] = None
    additional_impl_data: typing_extensions.Annotated[
        typing.Optional[ISearchDebugInfoAdditionalImplData],
        FieldMetadata(alias="additionalImplData"),
        pydantic.Field(alias="additionalImplData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
