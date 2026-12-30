

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SnippetExtraInfoSnippetCandidateInfoExtendedSnippet(UniversalBaseModel):
    """
    The extended version of this snippet.
    """

    num_chars: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="numChars"), pydantic.Field(alias="numChars")
    ] = None
    snippet_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="snippetText"), pydantic.Field(alias="snippetText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
