

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsCommunicationRelationshipArgument(UniversalBaseModel):
    """
    A relationship contact.
    """

    alias: typing.Optional[str] = pydantic.Field(default=None)
    """
    The alias of the relationship in the query, e.g. "mom".
    """

    canonical: typing.Optional[str] = pydantic.Field(default=None)
    """
    The canonical format of the relationship, e.g. "Mother".
    """

    canonical_lexical_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalLexicalMid"),
        pydantic.Field(
            alias="canonicalLexicalMid",
            description='Mid for an entity that has lexical data (a LexiconEntry). See https://g3doc.corp.google.com/nlp/generation/g3doc/lexical_data.md for for more information about lexical data. This is the canonical mid for this entity (eg. it would be /m/0lbxz for "mother" in EN even if user referred to "mom").',
        ),
    ] = None
    """
    Mid for an entity that has lexical data (a LexiconEntry). See https://g3doc.corp.google.com/nlp/generation/g3doc/lexical_data.md for for more information about lexical data. This is the canonical mid for this entity (eg. it would be /m/0lbxz for "mother" in EN even if user referred to "mom").
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
