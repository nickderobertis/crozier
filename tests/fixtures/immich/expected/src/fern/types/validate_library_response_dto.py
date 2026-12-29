

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .validate_library_import_path_response_dto import ValidateLibraryImportPathResponseDto


class ValidateLibraryResponseDto(UniversalBaseModel):
    import_paths: typing_extensions.Annotated[
        typing.Optional[typing.List[ValidateLibraryImportPathResponseDto]],
        FieldMetadata(alias="importPaths"),
        pydantic.Field(alias="importPaths", description="Validation results for import paths"),
    ] = None
    """
    Validation results for import paths
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
