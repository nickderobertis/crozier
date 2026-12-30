

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ke_governance_typed_regions_region_type import KeGovernanceTypedRegionsRegionType


class KeGovernanceTypedRegions(UniversalBaseModel):
    """
    Wrapper message containing list of regions and their corresponding type of region signal to use in data governance.
    """

    region_type: typing_extensions.Annotated[
        typing.Optional[KeGovernanceTypedRegionsRegionType],
        FieldMetadata(alias="regionType"),
        pydantic.Field(
            alias="regionType", description="The particular type of region should be explicitly set to disambiguate."
        ),
    ] = None
    """
    The particular type of region should be explicitly set to disambiguate.
    """

    regions: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Values are go/iii RegionCode in capital case. It is a good practice to keep elements in this list unique, although not enforced. In case of duplicated entries, they'll be treated as if there were only one entry of the same value.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
