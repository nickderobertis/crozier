

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_rankembed_mustang_mustang_rank_embed_info_compressed_embedding import (
    QualityRankembedMustangMustangRankEmbedInfoCompressedEmbedding,
)


class QualityRankembedMustangMustangRankEmbedInfo(UniversalBaseModel):
    """
    Used as Mustang attachment DO NOT: - ACCESS THE PROTO FIELDS DIRECTLY - USE THE DECODING LIBRARY IN quality/rankembed/mustang/fixed_point_decoding_helpers.h INSTEAD. - USE HARDCODED MustangRankEmbedInfo TEXT PROTOS IN TESTS! USE quality/rankembed/test_utils/mustang_rankembed_info_utils.h INSTEAD.
    """

    additional_fixed_point_encodings: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="additionalFixedPointEncodings"),
        pydantic.Field(
            alias="additionalFixedPointEncodings",
            description="Each of the repeated elements in this field has the same scheme as 'fixed_point_encoding'; See go/rankembed-astro-rule-set-dd",
        ),
    ] = None
    """
    Each of the repeated elements in this field has the same scheme as 'fixed_point_encoding'; See go/rankembed-astro-rule-set-dd
    """

    compressed_document_embedding: typing_extensions.Annotated[
        typing.Optional[QualityRankembedMustangMustangRankEmbedInfoCompressedEmbedding],
        FieldMetadata(alias="compressedDocumentEmbedding"),
        pydantic.Field(
            alias="compressedDocumentEmbedding",
            description="Each uint64 encodes 8 8-bit values for the quantized document embedding",
        ),
    ] = None
    """
    Each uint64 encodes 8 8-bit values for the quantized document embedding
    """

    fixed_point_encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fixedPointEncoding"),
        pydantic.Field(
            alias="fixedPointEncoding",
            description='This field replaces the above 3 "per-encoding-type-fields", where the encoding type (and the embedding type) are part of the encoding, and is stored in the first byte. The remaining bytes are the same as the previous 3 fields, but shifted by 1 byte. - byte[0]: encoding type & embedding type - byte[1....]: similar to the above depending on the encoding type.',
        ),
    ] = None
    """
    This field replaces the above 3 "per-encoding-type-fields", where the encoding type (and the embedding type) are part of the encoding, and is stored in the first byte. The remaining bytes are the same as the previous 3 fields, but shifted by 1 byte. - byte[0]: encoding type & embedding type - byte[1....]: similar to the above depending on the encoding type.
    """

    scaled_fixed_point4encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scaledFixedPoint4Encoding"),
        pydantic.Field(
            alias="scaledFixedPoint4Encoding",
            description="- byte[0]: version - bytes[1...4]: scalar - bytes[5,...]: the values, one byte per 2 values",
        ),
    ] = None
    """
    - byte[0]: version - bytes[1...4]: scalar - bytes[5,...]: the values, one byte per 2 values
    """

    scaled_fixed_point8encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scaledFixedPoint8Encoding"),
        pydantic.Field(
            alias="scaledFixedPoint8Encoding",
            description="- byte[0]: version - bytes[1...4]: scalar - bytes[5,...]: the values, one byte per value",
        ),
    ] = None
    """
    - byte[0]: version - bytes[1...4]: scalar - bytes[5,...]: the values, one byte per value
    """

    scaled_shifted_fixed_point4encoding: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="scaledShiftedFixedPoint4Encoding"),
        pydantic.Field(
            alias="scaledShiftedFixedPoint4Encoding",
            description="- byte[0]: version - bytes[1...4]: scalar - bytes[5...8]: shift - bytes[9,...]: the values, one byte per 2 values",
        ),
    ] = None
    """
    - byte[0]: version - bytes[1...4]: scalar - bytes[5...8]: shift - bytes[9,...]: the values, one byte per 2 values
    """

    version_and_improv_info: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="versionAndImprovInfo"),
        pydantic.Field(
            alias="versionAndImprovInfo",
            description="First 7 bits encode the version, then each chunk of 5 bits encode the index of a potential improv query (lsb to msb) -------|-----|-----|-----|-----|----- version| id1 | id2 | id3 | id4 | id5 where id1 is the index of the first improv query in the improv debug table. As of cl/270008220, this field only contains the version info. For backward compatibility, version still only uses the first 7 bits, and is still prepended by 5 1 bits.",
        ),
    ] = None
    """
    First 7 bits encode the version, then each chunk of 5 bits encode the index of a potential improv query (lsb to msb) -------|-----|-----|-----|-----|----- version| id1 | id2 | id3 | id4 | id5 where id1 is the index of the first improv query in the improv debug table. As of cl/270008220, this field only contains the version info. For backward compatibility, version still only uses the first 7 bits, and is still prepended by 5 1 bits.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
