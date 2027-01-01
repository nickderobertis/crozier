

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscoveredByRelationshipAssetScanner(enum.StrEnum):
    """
    The asset-scanner that discovered the relationship.
    """

    BURP = "burp"
    CLOUD_ENUMERATION = "cloudEnumeration"
    MASSCAN = "masscan"
    NESSUS = "nessus"
    OPEN_VAS = "openVAS"
    TARANTULA_BURP_V2 = "tarantulaBurpV2"
    CIDR_EXPANSION = "cidrExpansion"
    AMASS = "amass"
    FINGERPRINTER = "fingerprinter"
    EASM = "easm"

    def visit(
        self,
        burp: typing.Callable[[], T_Result],
        cloud_enumeration: typing.Callable[[], T_Result],
        masscan: typing.Callable[[], T_Result],
        nessus: typing.Callable[[], T_Result],
        open_vas: typing.Callable[[], T_Result],
        tarantula_burp_v2: typing.Callable[[], T_Result],
        cidr_expansion: typing.Callable[[], T_Result],
        amass: typing.Callable[[], T_Result],
        fingerprinter: typing.Callable[[], T_Result],
        easm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DiscoveredByRelationshipAssetScanner.BURP:
            return burp()
        if self is DiscoveredByRelationshipAssetScanner.CLOUD_ENUMERATION:
            return cloud_enumeration()
        if self is DiscoveredByRelationshipAssetScanner.MASSCAN:
            return masscan()
        if self is DiscoveredByRelationshipAssetScanner.NESSUS:
            return nessus()
        if self is DiscoveredByRelationshipAssetScanner.OPEN_VAS:
            return open_vas()
        if self is DiscoveredByRelationshipAssetScanner.TARANTULA_BURP_V2:
            return tarantula_burp_v2()
        if self is DiscoveredByRelationshipAssetScanner.CIDR_EXPANSION:
            return cidr_expansion()
        if self is DiscoveredByRelationshipAssetScanner.AMASS:
            return amass()
        if self is DiscoveredByRelationshipAssetScanner.FINGERPRINTER:
            return fingerprinter()
        if self is DiscoveredByRelationshipAssetScanner.EASM:
            return easm()
