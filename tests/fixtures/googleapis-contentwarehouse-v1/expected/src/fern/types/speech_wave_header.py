

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SpeechWaveHeader(UniversalBaseModel):
    """
    A general-purpose buffer to contain sequences of samples. When representing a waveform, the samples are the scalar values of an acoustic signal. When representing a sequence of feature frames, the samples are vector-valued frames.
    """

    atomic_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="atomicSize"),
        pydantic.Field(alias="atomicSize", description="Size of atomic type, in bytes."),
    ] = None
    """
    Size of atomic type, in bytes.
    """

    atomic_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="atomicType"),
        pydantic.Field(alias="atomicType", description="Numeric type of data elements (if generic)"),
    ] = None
    """
    Numeric type of data elements (if generic)
    """

    bit_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="bitRate"),
        pydantic.Field(
            alias="bitRate",
            description="For compressed signals with fixed bitrate, this is the number of bits per second.",
        ),
    ] = None
    """
    For compressed signals with fixed bitrate, this is the number of bits per second.
    """

    byte_order: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="byteOrder"),
        pydantic.Field(
            alias="byteOrder",
            description='Byte-order of the atomic_type When atomic_type == "char", byte_order should be always "1". When atomic_type == "int16", byte_order can be either "01" (Intel) or "10" (Motorola). Byte order should default to Intel when in question.',
        ),
    ] = None
    """
    Byte-order of the atomic_type When atomic_type == "char", byte_order should be always "1". When atomic_type == "int16", byte_order can be either "01" (Intel) or "10" (Motorola). Byte order should default to Intel when in question.
    """

    details: typing.Optional[str] = pydantic.Field(default=None)
    """
    Typically contains the parameter settings of the program that created the file.
    """

    dimension: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Array dimensions for a single sample. * For audio samples: * mono: rank==0, dimension==[1] * stereo: rank==0, dimension==[2] (samples are interleaved) * For typical ASR features representing energy, 12 MFCC coefficients, and first and second derivatives: * rank==1 and dimension==[39].
    """

    elements_per_sample: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="elementsPerSample"),
        pydantic.Field(
            alias="elementsPerSample",
            description='The number of atomic elements stored per sample. This is the product of all the entries in the dimension array. Written "out of order" in this file to be close to the dimension field, from which it can always be computed.',
        ),
    ] = None
    """
    The number of atomic elements stored per sample. This is the product of all the entries in the dimension array. Written "out of order" in this file to be close to the dimension field, from which it can always be computed.
    """

    rank: typing.Optional[int] = pydantic.Field(default=None)
    """
    The rank of each sample. For a waveform (signals that are sequences of scalar values), this is 0. For vector-valued signals (used as signals containing sequences of features, for example), this is 1. scalar=0, vector=1, matrix=2, ...
    """

    sample_coding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sampleCoding"),
        pydantic.Field(alias="sampleCoding", description='Sample encoding. Can be "ulaw".'),
    ] = None
    """
    Sample encoding. Can be "ulaw".
    """

    sample_rate: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="sampleRate"),
        pydantic.Field(
            alias="sampleRate", description="For periodic signals, this is the number samples per second, else 0.0"
        ),
    ] = None
    """
    For periodic signals, this is the number samples per second, else 0.0
    """

    sample_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sampleSize"),
        pydantic.Field(alias="sampleSize", description="Size of a single sample, in bytes."),
    ] = None
    """
    Size of a single sample, in bytes.
    """

    sample_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sampleType"),
        pydantic.Field(
            alias="sampleType",
            description='Structure of each sample. "generic" means that the samples are multi-dimensional arrays of atomic_type with the specified rank.',
        ),
    ] = None
    """
    Structure of each sample. "generic" means that the samples are multi-dimensional arrays of atomic_type with the specified rank.
    """

    start_time: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="startTime"),
        pydantic.Field(
            alias="startTime",
            description="Time origin for the signal, in seconds. Warning: Using float can result in rounding errors: float's smallest distance between two representable values (1 ULP; see https://en.wikipedia.org/wiki/Unit_in_the_last_place) between 1024 and 2048 (representing ~17-34 min) is 0.0001220703125, what is approximately double of what we need to represent 1 sample in a 16 kHz sample rate audio. The error is double in the 2048s-4096s, 4x in the 4096s-8192s range etc. Higher sample rate encounters rounding errors earlier: with 96 kHz, rounding errors start at ~2 min (128s).",
        ),
    ] = None
    """
    Time origin for the signal, in seconds. Warning: Using float can result in rounding errors: float's smallest distance between two representable values (1 ULP; see https://en.wikipedia.org/wiki/Unit_in_the_last_place) between 1024 and 2048 (representing ~17-34 min) is 0.0001220703125, what is approximately double of what we need to represent 1 sample in a 16 kHz sample rate audio. The error is double in the 2048s-4096s, 4x in the 4096s-8192s range etc. Higher sample rate encounters rounding errors earlier: with 96 kHz, rounding errors start at ~2 min (128s).
    """

    total_samples: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="totalSamples"),
        pydantic.Field(
            alias="totalSamples",
            description="The number of samples in file. Can be inferred for generics from file size.",
        ),
    ] = None
    """
    The number of samples in file. Can be inferred for generics from file size.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
