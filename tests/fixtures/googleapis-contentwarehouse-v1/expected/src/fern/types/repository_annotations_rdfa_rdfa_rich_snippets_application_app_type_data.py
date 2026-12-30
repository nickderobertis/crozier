

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationAppTypeData(UniversalBaseModel):
    play_store_app_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="playStoreAppType"),
        pydantic.Field(
            alias="playStoreAppType",
            description="Top level app category type (GAME or APPLICATION). Copied from playwright.",
        ),
    ] = None
    """
    Top level app category type (GAME or APPLICATION). Copied from playwright.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
