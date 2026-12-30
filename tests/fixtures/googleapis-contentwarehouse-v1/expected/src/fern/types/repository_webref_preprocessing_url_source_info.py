

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_preprocessing_url_source_info_source import RepositoryWebrefPreprocessingUrlSourceInfoSource


class RepositoryWebrefPreprocessingUrlSourceInfo(UniversalBaseModel):
    """
    Information about where the url comes from.
    """

    original_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalUrl"), pydantic.Field(alias="originalUrl")
    ] = None
    source: typing.Optional[RepositoryWebrefPreprocessingUrlSourceInfoSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
