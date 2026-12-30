

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityRankembedMustangMustangRankEmbedInfoCompressedEmbedding(UniversalBaseModel):
    packed_value: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="packedValue"),
        pydantic.Field(alias="packedValue", description="using fixed64 instead of uint64 saves ~14% is storage"),
    ] = None
    """
    using fixed64 instead of uint64 saves ~14% is storage
    """

    value: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
