

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExternalRelationshipTargetService(enum.StrEnum):
    """
    The type of the external service, holding the "target" entity.
    """

    ASSET_DISCOVERY = "assetDiscovery"
    FRACTAL_SCAN = "fractalScan"
    XPANSE = "xpanse"

    def visit(
        self,
        asset_discovery: typing.Callable[[], T_Result],
        fractal_scan: typing.Callable[[], T_Result],
        xpanse: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExternalRelationshipTargetService.ASSET_DISCOVERY:
            return asset_discovery()
        if self is ExternalRelationshipTargetService.FRACTAL_SCAN:
            return fractal_scan()
        if self is ExternalRelationshipTargetService.XPANSE:
            return xpanse()
