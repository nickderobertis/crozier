

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .source_predefined_source import SourcePredefinedSource


class Source(UniversalBaseModel):
    """
    Defines sources for the suggest/search APIs.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Source name for content indexed by the Indexing API.
    """

    predefined_source: typing_extensions.Annotated[
        typing.Optional[SourcePredefinedSource],
        FieldMetadata(alias="predefinedSource"),
        pydantic.Field(alias="predefinedSource", description="Predefined content source for Google Apps."),
    ] = None
    """
    Predefined content source for Google Apps.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
