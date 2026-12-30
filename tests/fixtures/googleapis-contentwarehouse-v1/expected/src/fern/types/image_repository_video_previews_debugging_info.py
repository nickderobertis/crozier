

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ImageRepositoryVideoPreviewsDebuggingInfo(UniversalBaseModel):
    last_amarna_processing_time: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastAmarnaProcessingTime"),
        pydantic.Field(alias="lastAmarnaProcessingTime", description="Last Amarna processing timestamp."),
    ] = None
    """
    Last Amarna processing timestamp.
    """

    processing_engine: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="processingEngine"),
        pydantic.Field(
            alias="processingEngine", description="The underlying processing engine, like 'viper' or 'kronos'."
        ),
    ] = None
    """
    The underlying processing engine, like 'viper' or 'kronos'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
