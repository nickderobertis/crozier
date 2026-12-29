

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PairwiseQVersionedItem(UniversalBaseModel):
    """
    Message representing a versioned PairwiseQ scores used for experimentation. This protobuf is copied from quality_nsr_pairwiseq::PairwiseQVersionedItem.
    """

    confidence_value: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="confidenceValue"),
        pydantic.Field(
            alias="confidenceValue", description="The PairwiseQ confidence value corresponding to this version."
        ),
    ] = None
    """
    The PairwiseQ confidence value corresponding to this version.
    """

    value: typing.Optional[float] = pydantic.Field(default=None)
    """
    The PairwiseQ value corresponding to this version.
    """

    version_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="versionId"),
        pydantic.Field(alias="versionId", description="The version id."),
    ] = None
    """
    The version id.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
