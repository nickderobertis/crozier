

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_localized_alternate_name import IndexingConverterLocalizedAlternateName
from .indexing_dups_computed_localized_alternate_names_locale_entry import (
    IndexingDupsComputedLocalizedAlternateNamesLocaleEntry,
)


class CompositeDocLocalizedVariations(UniversalBaseModel):
    dups_computed_alternate_names: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingDupsComputedLocalizedAlternateNamesLocaleEntry]],
        FieldMetadata(alias="dupsComputedAlternateNames"),
        pydantic.Field(
            alias="dupsComputedAlternateNames",
            description="A subset of computed variations, only the members which are dups to the main url. Used during serving for swapping in the URL based on regional and language preferences of the user.",
        ),
    ] = None
    """
    A subset of computed variations, only the members which are dups to the main url. Used during serving for swapping in the URL based on regional and language preferences of the user.
    """

    webmaster_alternate_names: typing_extensions.Annotated[
        typing.Optional[typing.List[IndexingConverterLocalizedAlternateName]],
        FieldMetadata(alias="webmasterAlternateNames"),
        pydantic.Field(
            alias="webmasterAlternateNames",
            description="All localized alternate names provided by the webmaster (canonical and dups, indexed and not-indexed). Used on the ranking side for swapping out results based on the webmaster preference.",
        ),
    ] = None
    """
    All localized alternate names provided by the webmaster (canonical and dups, indexed and not-indexed). Used on the ranking side for swapping out results based on the webmaster preference.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
