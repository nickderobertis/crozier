

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowTrigger(enum.StrEnum):
    """
    Plugin trigger type
    """

    ASSET_CREATE = "AssetCreate"
    ASSET_METADATA_EXTRACTION = "AssetMetadataExtraction"
    ASSET_TAGGED = "AssetTagged"

    def visit(
        self,
        asset_create: typing.Callable[[], T_Result],
        asset_metadata_extraction: typing.Callable[[], T_Result],
        asset_tagged: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WorkflowTrigger.ASSET_CREATE:
            return asset_create()
        if self is WorkflowTrigger.ASSET_METADATA_EXTRACTION:
            return asset_metadata_extraction()
        if self is WorkflowTrigger.ASSET_TAGGED:
            return asset_tagged()
