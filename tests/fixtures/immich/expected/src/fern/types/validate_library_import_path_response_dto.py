

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ValidateLibraryImportPathResponseDto(UniversalBaseModel):
    import_path: typing_extensions.Annotated[
        str, FieldMetadata(alias="importPath"), pydantic.Field(alias="importPath", description="Import path")
    ]
    """
    Import path
    """

    is_valid: typing_extensions.Annotated[
        bool, FieldMetadata(alias="isValid"), pydantic.Field(alias="isValid", description="Is valid")
    ]
    """
    Is valid
    """

    message: typing.Optional[str] = pydantic.Field(default=None)
    """
    Validation message
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
