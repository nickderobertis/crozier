

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .pseudo_video_data_transcript import PseudoVideoDataTranscript


class PseudoVideoData(UniversalBaseModel):
    """
    Available tags: 14+
    """

    asr_model: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AsrModel"),
        pydantic.Field(alias="AsrModel", description="ASR model MPM version."),
    ] = None
    """
    ASR model MPM version.
    """

    doc_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="DocKey"),
        pydantic.Field(
            alias="DocKey",
            description="This should be the MustangDocId, we need to figure out how to generate a uint64 given the int64 we have in data_set",
        ),
    ] = None
    """
    This should be the MustangDocId, we need to figure out how to generate a uint64 given the int64 we have in data_set
    """

    lang: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Lang"),
        pydantic.Field(alias="Lang", description="Language of the recognizer used to generate transcript."),
    ] = None
    """
    Language of the recognizer used to generate transcript.
    """

    mustang_doc_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="MustangDocId"),
        pydantic.Field(
            alias="MustangDocId",
            description="This is the videodocid associate to the http://video.google.com/videoplay?docid= NUMBER",
        ),
    ] = None
    """
    This is the videodocid associate to the http://video.google.com/videoplay?docid= NUMBER
    """

    url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="Url"), pydantic.Field(alias="Url", description="URL for document.")
    ] = None
    """
    URL for document.
    """

    s3mode: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="s3Mode"), pydantic.Field(alias="s3Mode")
    ] = None
    s3model_info_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="s3ModelInfoLabel"),
        pydantic.Field(alias="s3ModelInfoLabel", description="S3 ASR model info."),
    ] = None
    """
    S3 ASR model info.
    """

    transcript: typing.Optional[PseudoVideoDataTranscript] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
