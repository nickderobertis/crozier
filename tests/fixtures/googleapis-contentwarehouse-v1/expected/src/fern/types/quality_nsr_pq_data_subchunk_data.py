

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityNsrPqDataSubchunkData(UniversalBaseModel):
    """
    Data used to compute delta_subchunk_adjustment. (I.e, the subchunks looked up, with their confidences and weights). This data is not propagated to ascorer.
    """

    confidence: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence associated with the chunk.
    """

    delta_nsr: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="deltaNsr"),
        pydantic.Field(alias="deltaNsr", description="Subchunk delta in nsr."),
    ] = None
    """
    Subchunk delta in nsr.
    """

    page_weight: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pageWeight"),
        pydantic.Field(
            alias="pageWeight", description="Weight with which this document belong to this subchunk (greater than 0)."
        ),
    ] = None
    """
    Weight with which this document belong to this subchunk (greater than 0).
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of this chunk. Eg, ymyl_health, d2v, etc.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
