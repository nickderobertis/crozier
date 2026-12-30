

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_fprint_modifier_proto import RepositoryWebrefFprintModifierProto
from .repository_webref_localized_string_source_type import RepositoryWebrefLocalizedStringSourceType


class RepositoryWebrefLocalizedString(UniversalBaseModel):
    """
    Next available tag: 8.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The domain name from which results come, e.g. "play.google.com".
    """

    fprint_modifier: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefFprintModifierProto],
        FieldMetadata(alias="fprintModifier"),
        pydantic.Field(
            alias="fprintModifier",
            description="FprintModifier describing the formatting of the string. If fprint_modifier is set, then original_string, language and region should not be set.",
        ),
    ] = None
    """
    FprintModifier describing the formatting of the string. If fprint_modifier is set, then original_string, language and region should not be set.
    """

    language: typing.Optional[str] = pydantic.Field(default=None)
    """
    The language in the III standard (http://go/iii)
    """

    normalized_string: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="normalizedString"), pydantic.Field(alias="normalizedString")
    ] = None
    original_string: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalString"), pydantic.Field(alias="originalString")
    ] = None
    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    The region in the III standard (http://go/iii)
    """

    source_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefLocalizedStringSourceType],
        FieldMetadata(alias="sourceType"),
        pydantic.Field(alias="sourceType", description="Which querybase pipeline the data comes from."),
    ] = None
    """
    Which querybase pipeline the data comes from.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
