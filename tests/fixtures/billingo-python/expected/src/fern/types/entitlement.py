

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Entitlement(enum.StrEnum):
    """

    * `AAM` - Alanyi adómentesség
    * `ANTIQUES` - Különbözet szerinti szabályozás - gyűjteménydarabok és régiségek -
    * `ARTWORK` - Különbözet szerinti szabályozás - műalkotások -
    * `ATK` - Áfa tv. tárgyi hatályán kívüli ügylet
    * `EAM` - Áfamentes termékexport, azzal egy tekintet alá eső értékesítések, nemzetközi közlekedéshez kapcsolódó áfamentes ügyletek (Áfa tv. 98-109. §)
    * `EUE` - EU más tagállamában áfaköteles (áfa fizetésére az értékesítő köteles)
    * `EUFAD37` - Áfa tv. 37. § (1) bekezdése alapján a szolgáltatás teljesítése helye az EU más tagállama (áfa fizetésére a vevő köteles)
    * `EUFADE` - Áfa tv. egyéb rendelkezése szerint a teljesítés helye EU más tagállama (áfa fizetésére a vevő kötelezett)
    * `HO` - Áfa tv. szerint EU-n kívül teljesített ügylet
    * `KBAET` - Más tagállamba irányuló áfamentes termékértékesítés (Áfa tv. 89. §)
    * `NAM_1` - Áfamentes közvetítői tevékenység (Áfa tv. 110. §)
    * `NAM_2` - Termékek nemzetközi forgalmához kapcsolódó áfamentes ügylet (Áfa tv. 111-118. §)
    * `SECOND_HAND` - Különbözet szerinti szabályozás - használt cikkek -
    * `TAM` - Tevékenység közérdekű jellegére vagy egyéb sajátos jellegére tekintettel áfamentes (Áfa tv. 85-87.§)
    * `TRAVEL_AGENCY` - Különbözet szerinti szabályozás - utazási irodák -
    """

    AAM = "AAM"
    ANTIQUES = "ANTIQUES"
    ARTWORK = "ARTWORK"
    ATK = "ATK"
    EAM = "EAM"
    EUE = "EUE"
    EUFAD37 = "EUFAD37"
    EUFADE = "EUFADE"
    HO = "HO"
    KBAET = "KBAET"
    NAM1 = "NAM_1"
    NAM2 = "NAM_2"
    SECOND_HAND = "SECOND_HAND"
    TAM = "TAM"
    TRAVEL_AGENCY = "TRAVEL_AGENCY"

    def visit(
        self,
        aam: typing.Callable[[], T_Result],
        antiques: typing.Callable[[], T_Result],
        artwork: typing.Callable[[], T_Result],
        atk: typing.Callable[[], T_Result],
        eam: typing.Callable[[], T_Result],
        eue: typing.Callable[[], T_Result],
        eufad37: typing.Callable[[], T_Result],
        eufade: typing.Callable[[], T_Result],
        ho: typing.Callable[[], T_Result],
        kbaet: typing.Callable[[], T_Result],
        nam1: typing.Callable[[], T_Result],
        nam2: typing.Callable[[], T_Result],
        second_hand: typing.Callable[[], T_Result],
        tam: typing.Callable[[], T_Result],
        travel_agency: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Entitlement.AAM:
            return aam()
        if self is Entitlement.ANTIQUES:
            return antiques()
        if self is Entitlement.ARTWORK:
            return artwork()
        if self is Entitlement.ATK:
            return atk()
        if self is Entitlement.EAM:
            return eam()
        if self is Entitlement.EUE:
            return eue()
        if self is Entitlement.EUFAD37:
            return eufad37()
        if self is Entitlement.EUFADE:
            return eufade()
        if self is Entitlement.HO:
            return ho()
        if self is Entitlement.KBAET:
            return kbaet()
        if self is Entitlement.NAM1:
            return nam1()
        if self is Entitlement.NAM2:
            return nam2()
        if self is Entitlement.SECOND_HAND:
            return second_hand()
        if self is Entitlement.TAM:
            return tam()
        if self is Entitlement.TRAVEL_AGENCY:
            return travel_agency()
