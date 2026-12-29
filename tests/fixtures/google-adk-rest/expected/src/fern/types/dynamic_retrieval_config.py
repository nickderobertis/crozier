

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dynamic_retrieval_config_mode import DynamicRetrievalConfigMode


class DynamicRetrievalConfig(UniversalBaseModel):
    """
    Describes the options to customize dynamic retrieval.
    """

    dynamic_threshold: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="dynamicThreshold"),
        pydantic.Field(
            alias="dynamicThreshold",
            description="Optional. The threshold to be used in dynamic retrieval. If not set, a system default value is used.",
        ),
    ] = None
    """
    Optional. The threshold to be used in dynamic retrieval. If not set, a system default value is used.
    """

    mode: typing.Optional[DynamicRetrievalConfigMode] = pydantic.Field(default=None)
    """
    The mode of the predictor to be used in dynamic retrieval.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
