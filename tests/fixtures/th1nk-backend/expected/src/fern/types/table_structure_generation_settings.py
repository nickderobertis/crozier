

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .remove_footer_settings import RemoveFooterSettings
from .remove_header_settings import RemoveHeaderSettings
from .remove_invalid_rows_settings import RemoveInvalidRowsSettings
from .remove_keywords_settings import RemoveKeywordsSettings
from .remove_leading_column_settings import RemoveLeadingColumnSettings
from .remove_trailing_column_settings import RemoveTrailingColumnSettings


class TableStructureGenerationSettings(UniversalBaseModel):
    remove_header: typing_extensions.Annotated[
        typing.Optional[RemoveHeaderSettings], FieldMetadata(alias="removeHeader"), pydantic.Field(alias="removeHeader")
    ] = None
    remove_footer: typing_extensions.Annotated[
        typing.Optional[RemoveFooterSettings], FieldMetadata(alias="removeFooter"), pydantic.Field(alias="removeFooter")
    ] = None
    remove_trailing_column: typing_extensions.Annotated[
        typing.Optional[RemoveTrailingColumnSettings],
        FieldMetadata(alias="removeTrailingColumn"),
        pydantic.Field(alias="removeTrailingColumn"),
    ] = None
    remove_leading_column: typing_extensions.Annotated[
        typing.Optional[RemoveLeadingColumnSettings],
        FieldMetadata(alias="removeLeadingColumn"),
        pydantic.Field(alias="removeLeadingColumn"),
    ] = None
    remove_invalid_rows: typing_extensions.Annotated[
        typing.Optional[RemoveInvalidRowsSettings],
        FieldMetadata(alias="removeInvalidRows"),
        pydantic.Field(alias="removeInvalidRows"),
    ] = None
    remove_keywords: typing_extensions.Annotated[
        typing.Optional[RemoveKeywordsSettings],
        FieldMetadata(alias="removeKeywords"),
        pydantic.Field(alias="removeKeywords"),
    ] = None
    max_iterations: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxIterations"), pydantic.Field(alias="maxIterations")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
