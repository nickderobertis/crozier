

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_salient_terms_signal_data_source import QualitySalientTermsSignalDataSource


class QualitySalientTermsSignalData(UniversalBaseModel):
    """
    SignalData stores signal-specific salient-term-set-level information. Stores mostly internal data as it is one of the primary data structures used in the populators.
    """

    bias: typing.Optional[float] = pydantic.Field(default=None)
    """
    A fixed bias for this signal, the higher the stronger. This can be used to balance the weight of signals independently of the confidence we give it. This field is only available in debug mode.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    The measurement of how much we trust this signal. Range: [0.0, 1.0] This field is available is both debug and non-debug mode.
    """

    half_salience: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="halfSalience"),
        pydantic.Field(
            alias="halfSalience",
            description="Raw saliences equal to half_salience will be equal to 0.5 normalized. Range: [0, volume]. This field is only available in debug mode.",
        ),
    ] = None
    """
    Raw saliences equal to half_salience will be equal to 0.5 normalized. Range: [0, volume]. This field is only available in debug mode.
    """

    noise_correction: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="noiseCorrection"),
        pydantic.Field(
            alias="noiseCorrection",
            description="The minimum TF for a term not to be considered noise. While the possible range of values for this field is [0, observed_volume], it is expected to be a somewhat small percentage of observed_volume (e.g. 5%). This field is only available in debug mode.",
        ),
    ] = None
    """
    The minimum TF for a term not to be considered noise. While the possible range of values for this field is [0, observed_volume], it is expected to be a somewhat small percentage of observed_volume (e.g. 5%). This field is only available in debug mode.
    """

    observed_confidence: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="observedConfidence"),
        pydantic.Field(
            alias="observedConfidence",
            description="The measurement of how much we trust this signal, calculated using the observed volume. Range: [0.0, 1.0] This field is only available in debug mode.",
        ),
    ] = None
    """
    The measurement of how much we trust this signal, calculated using the observed volume. Range: [0.0, 1.0] This field is only available in debug mode.
    """

    observed_volume: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="observedVolume"),
        pydantic.Field(
            alias="observedVolume",
            description="The amount of signal we observed for a document. Range: [0.0, +infinity) This field is only available in debug mode.",
        ),
    ] = None
    """
    The amount of signal we observed for a document. Range: [0.0, +infinity) This field is only available in debug mode.
    """

    raw_volume: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="rawVolume"),
        pydantic.Field(
            alias="rawVolume",
            description="The amount of raw signal we observed for a document. Range: [0.0, +infinity) This field is only available in debug mode.",
        ),
    ] = None
    """
    The amount of raw signal we observed for a document. Range: [0.0, +infinity) This field is only available in debug mode.
    """

    source: typing.Optional[QualitySalientTermsSignalDataSource] = pydantic.Field(default=None)
    """
    source is the type of the signal of this SignalData.
    """

    volume: typing.Optional[float] = pydantic.Field(default=None)
    """
    The amount of signal left after applying all corrections. Range: [0.0, +infinity) This field is only available in debug mode.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
