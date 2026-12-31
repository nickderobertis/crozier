

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset_relationship import AssetRelationship
from .discovered_by_relationship_asset_scanner import DiscoveredByRelationshipAssetScanner


class DiscoveredByRelationship(AssetRelationship):
    """
    Relationship indicating the source asset was discovered by scanning the target asset. Discovered-by relationships extend the uniqueness constraint to allow multiple pairs of this relationship-type between a pair of assets however each such relationship must have a unique asset-scanner property.
    """

    asset_scanner: typing_extensions.Annotated[
        DiscoveredByRelationshipAssetScanner,
        FieldMetadata(alias="assetScanner"),
        pydantic.Field(alias="assetScanner", description="The asset-scanner that discovered the relationship."),
    ]
    """
    The asset-scanner that discovered the relationship.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
