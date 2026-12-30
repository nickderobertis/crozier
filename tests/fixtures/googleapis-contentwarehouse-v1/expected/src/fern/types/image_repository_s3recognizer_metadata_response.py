

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageRepositoryS3RecognizerMetadataResponse(UniversalBaseModel):
    """
    This proto is trimmed down from RecognizerMetadataResponse in google3/speech/service/s3/services/recognizer/recognizer.proto
    """

    mode: typing.Optional[str] = None
    model_info_label: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="modelInfoLabel"), pydantic.Field(alias="modelInfoLabel")
    ] = None
    service_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="serviceName"), pydantic.Field(alias="serviceName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
