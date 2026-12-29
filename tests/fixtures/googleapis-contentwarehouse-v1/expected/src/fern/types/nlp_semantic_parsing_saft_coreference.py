

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingSaftCoreference(UniversalBaseModel):
    """
    Identifies a coreference mention (pronoun or nominal) resolved to an entity.
    """

    category: typing.Optional[str] = pydantic.Field(default=None)
    """
    Categories can be either a $PronounMention or $NominalMention.
    """

    raw_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rawText"),
        pydantic.Field(alias="rawText", description="The substring of the raw query spanned by this annotation."),
    ] = None
    """
    The substring of the raw query spanned by this annotation.
    """

    referent_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="referentText"),
        pydantic.Field(alias="referentText", description="The name of the entity this mentions refers to."),
    ] = None
    """
    The name of the entity this mentions refers to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
