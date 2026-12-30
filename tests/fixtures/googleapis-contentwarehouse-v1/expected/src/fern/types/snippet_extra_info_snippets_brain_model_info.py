

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SnippetExtraInfoSnippetsBrainModelInfo(UniversalBaseModel):
    """
    Log model name, partition and input processor used to generate SnippetsBrain scores, if SnippetsBrain debugging is enabled.
    """

    ng3model_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="ng3ModelName"), pydantic.Field(alias="ng3ModelName")
    ] = None
    snippetsbrain_model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetsbrainModelName"),
        pydantic.Field(
            alias="snippetsbrainModelName", description="The below fields are populated by SnippetFlow in superroot."
        ),
    ] = None
    """
    The below fields are populated by SnippetFlow in superroot.
    """

    snippetsbrain_model_partition: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetsbrainModelPartition"),
        pydantic.Field(alias="snippetsbrainModelPartition"),
    ] = None
    snippetsbrain_tokenizer_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="snippetsbrainTokenizerType"),
        pydantic.Field(alias="snippetsbrainTokenizerType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
