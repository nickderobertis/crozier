

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ke_governance_typed_regions import KeGovernanceTypedRegions


class StorageGraphBfgUmpPolicyMetadata(UniversalBaseModel):
    """
    Metadata fields for UMP. A piece of data satisfies UMP policy if: (data access region is in the `regions_allowed` list) AND (data access time >= availability_start_timestamp) AND (data access time < availability_end_timestamp)
    """

    availability_ends: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="availabilityEnds"),
        pydantic.Field(
            alias="availabilityEnds", description="Timestamp after which data with this policy cannot be used."
        ),
    ] = None
    """
    Timestamp after which data with this policy cannot be used.
    """

    availability_starts: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="availabilityStarts"),
        pydantic.Field(
            alias="availabilityStarts", description="Timestamp before which data with this policy cannot be used."
        ),
    ] = None
    """
    Timestamp before which data with this policy cannot be used.
    """

    regions_allowed: typing_extensions.Annotated[
        typing.Optional[KeGovernanceTypedRegions],
        FieldMetadata(alias="regionsAllowed"),
        pydantic.Field(alias="regionsAllowed"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
