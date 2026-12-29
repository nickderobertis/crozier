

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_lexical_range import RepositoryWebrefLexicalRange


class RepositoryWebrefLexicalAnnotation(UniversalBaseModel):
    """
    LexicalAnnotation is public lightweight serving structure for both WordGraph features and LWT annotations to expose lexical information downstream from RefX, e.g. in LooseParser.
    """

    lexical_range: typing_extensions.Annotated[
        typing.Optional[typing.List[RepositoryWebrefLexicalRange]],
        FieldMetadata(alias="lexicalRange"),
        pydantic.Field(alias="lexicalRange"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
