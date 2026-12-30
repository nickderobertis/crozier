

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryWebrefRefconRefconNameInfo(UniversalBaseModel):
    """
    Refcon name representation in split concepts sstable. This is a simplified version of repository_webref.GlobalNameInfo.
    """

    confidence: typing.Optional[float] = None
    idf_score: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="idfScore"), pydantic.Field(alias="idfScore")
    ] = None
    is_generated_name: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isGeneratedName"), pydantic.Field(alias="isGeneratedName")
    ] = None
    is_i18n_name: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isI18nName"), pydantic.Field(alias="isI18nName")
    ] = None
    is_strong_identifier: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isStrongIdentifier"), pydantic.Field(alias="isStrongIdentifier")
    ] = None
    is_translated_name: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isTranslatedName"), pydantic.Field(alias="isTranslatedName")
    ] = None
    language: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Languages of the name, unknown language is not kept. TODO(b/145976266) Don't use the deprecated language enum.
    """

    name_prior: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="namePrior"),
        pydantic.Field(
            alias="namePrior", description='Name prior to use. We read this from the prior for the "unknown" language.'
        ),
    ] = None
    """
    Name prior to use. We read this from the prior for the "unknown" language.
    """

    normalized_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedName"),
        pydantic.Field(alias="normalizedName", description="The normalized name."),
    ] = None
    """
    The normalized name.
    """

    original_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="originalName"),
        pydantic.Field(alias="originalName", description="Filled only if different than normalized_name."),
    ] = None
    """
    Filled only if different than normalized_name.
    """

    score: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
