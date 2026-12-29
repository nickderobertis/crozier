

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .screening_operator_configuration_actions import ScreeningOperatorConfigurationActions
from .screening_operator_configuration_silhouette import ScreeningOperatorConfigurationSilhouette


class ScreeningOperatorConfiguration(UniversalBaseModel):
    sample_interval: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sampleInterval"),
        pydantic.Field(alias="sampleInterval", description="Interval between sample capturing"),
    ] = None
    """
    Interval between sample capturing
    """

    offset: typing.Optional[float] = pydantic.Field(default=None)
    """
    Alarm threshold margin
    """

    silhouette: typing.Optional[ScreeningOperatorConfigurationSilhouette] = pydantic.Field(default=None)
    """
    Silhouette presented on stream
    """

    actions: typing.Optional[ScreeningOperatorConfigurationActions] = None
    samples_limit: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="samplesLimit"),
        pydantic.Field(alias="samplesLimit", description="Number of required captured samples"),
    ] = None
    """
    Number of required captured samples
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
