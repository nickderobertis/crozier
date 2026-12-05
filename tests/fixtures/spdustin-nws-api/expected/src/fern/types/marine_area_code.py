

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MarineAreaCode(enum.StrEnum):
    """
    Marine area code as defined in NWS Directive 10-302:
      * AM: Western North Atlantic Ocean and along U.S. East Coast south of Currituck Beach Light NC following the coastline into Gulf of Mexico to Ocean Reef FL including the Caribbean
      * AN: Western North Atlantic Ocean and along U.S. East Coast from Canadian border south to Currituck Beach Light NC
      * GM: Gulf of Mexico and along the U.S. Gulf Coast from the Mexican border to Ocean Reef FL
      * LC: Lake St. Clair
      * LE: Lake Erie
      * LH: Lake Huron
      * LM: Lake Michigan
      * LO: Lake Ontario
      * LS: Lake Superior
      * PH: Central Pacific Ocean including Hawaiian waters
      * PK: North Pacific Ocean near Alaska and along Alaska coastline including the Bering Sea and the Gulf of Alaska
      * PM: Western Pacific Ocean including Mariana Island waters
      * PS: South Central Pacific Ocean including American Samoa waters
      * PZ: Eastern North Pacific Ocean and along U.S. West Coast from Canadian border to Mexican border
      * SL: St. Lawrence River above St. Regis
    """

    AM = "AM"
    AN = "AN"
    GM = "GM"
    LC = "LC"
    LE = "LE"
    LH = "LH"
    LM = "LM"
    LO = "LO"
    LS = "LS"
    PH = "PH"
    PK = "PK"
    PM = "PM"
    PS = "PS"
    PZ = "PZ"
    SL = "SL"

    def visit(
        self,
        am: typing.Callable[[], T_Result],
        an: typing.Callable[[], T_Result],
        gm: typing.Callable[[], T_Result],
        lc: typing.Callable[[], T_Result],
        le: typing.Callable[[], T_Result],
        lh: typing.Callable[[], T_Result],
        lm: typing.Callable[[], T_Result],
        lo: typing.Callable[[], T_Result],
        ls: typing.Callable[[], T_Result],
        ph: typing.Callable[[], T_Result],
        pk: typing.Callable[[], T_Result],
        pm: typing.Callable[[], T_Result],
        ps: typing.Callable[[], T_Result],
        pz: typing.Callable[[], T_Result],
        sl: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MarineAreaCode.AM:
            return am()
        if self is MarineAreaCode.AN:
            return an()
        if self is MarineAreaCode.GM:
            return gm()
        if self is MarineAreaCode.LC:
            return lc()
        if self is MarineAreaCode.LE:
            return le()
        if self is MarineAreaCode.LH:
            return lh()
        if self is MarineAreaCode.LM:
            return lm()
        if self is MarineAreaCode.LO:
            return lo()
        if self is MarineAreaCode.LS:
            return ls()
        if self is MarineAreaCode.PH:
            return ph()
        if self is MarineAreaCode.PK:
            return pk()
        if self is MarineAreaCode.PM:
            return pm()
        if self is MarineAreaCode.PS:
            return ps()
        if self is MarineAreaCode.PZ:
            return pz()
        if self is MarineAreaCode.SL:
            return sl()
