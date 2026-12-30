

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VertexRagStoreRagResource(UniversalBaseModel):
    """
    The definition of the Rag resource.

    This data type is not supported in Gemini API.
    """

    rag_corpus: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="ragCorpus"),
        pydantic.Field(
            alias="ragCorpus",
            description="Optional. RagCorpora resource name. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`",
        ),
    ] = None
    """
    Optional. RagCorpora resource name. Format: `projects/{project}/locations/{location}/ragCorpora/{rag_corpus}`
    """

    rag_file_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="ragFileIds"),
        pydantic.Field(
            alias="ragFileIds",
            description="Optional. rag_file_id. The files should be in the same rag_corpus set in rag_corpus field.",
        ),
    ] = None
    """
    Optional. rag_file_id. The files should be in the same rag_corpus set in rag_corpus field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
