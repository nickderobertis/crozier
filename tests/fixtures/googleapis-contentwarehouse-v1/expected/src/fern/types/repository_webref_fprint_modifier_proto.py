

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_fprint_modifier_proto_namespace_type import RepositoryWebrefFprintModifierProtoNamespaceType


class RepositoryWebrefFprintModifierProto(UniversalBaseModel):
    """
    --------------------------------------------------------------------------- Enums defining the available modifier options.
    """

    language: typing.Optional[int] = pydantic.Field(default=None)
    """
    i18.languages.Language enum defined in i18n/languages/proto/languages.proto UNKNOWN_LANGUAGE
    """

    namespace_type: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefFprintModifierProtoNamespaceType],
        FieldMetadata(alias="namespaceType"),
        pydantic.Field(alias="namespaceType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
