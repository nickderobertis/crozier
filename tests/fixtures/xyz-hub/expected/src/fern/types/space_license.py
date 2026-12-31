

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpaceLicense(enum.StrEnum):
    """
    Information about the license bound to the data within the space.
    """

    AFL30 = "AFL-3.0"
    APACHE20 = "Apache-2.0"
    ARTISTIC20 = "Artistic-2.0"
    BSL10 = "BSL-1.0"
    BSD2CLAUSE = "BSD-2-Clause"
    BSD3CLAUSE = "BSD-3-Clause"
    BSD3CLAUSE_CLEAR = "BSD-3-Clause-Clear"
    CC010 = "CC0-1.0"
    CC_BY40 = "CC-BY-4.0"
    CC_BY_SA40 = "CC-BY-SA-4.0"
    WTFPL = "WTFPL"
    ECL10 = "ECL-1.0"
    ECL20 = "ECL-2.0"
    EUPL11 = "EUPL-1.1"
    AGPL30ONLY = "AGPL-3.0-only"
    GPL20ONLY = "GPL-2.0-only"
    GPL30ONLY = "GPL-3.0-only"
    LGPL21ONLY = "LGPL-2.1-only"
    LGPL30ONLY = "LGPL-3.0-only"
    ISC = "ISC"
    LPPL13C = "LPPL-1.3c"
    MS_PL = "MS-PL"
    MIT = "MIT"
    MPL20 = "MPL-2.0"
    OSL30 = "OSL-3.0"
    POSTGRE_SQL = "PostgreSQL"
    OFL11 = "OFL-1.1"
    NCSA = "NCSA"
    UNLICENSE = "Unlicense"
    ZLIB = "Zlib"
    O_DB_L10 = "ODbL-1.0"

    def visit(
        self,
        afl30: typing.Callable[[], T_Result],
        apache20: typing.Callable[[], T_Result],
        artistic20: typing.Callable[[], T_Result],
        bsl10: typing.Callable[[], T_Result],
        bsd2clause: typing.Callable[[], T_Result],
        bsd3clause: typing.Callable[[], T_Result],
        bsd3clause_clear: typing.Callable[[], T_Result],
        cc010: typing.Callable[[], T_Result],
        cc_by40: typing.Callable[[], T_Result],
        cc_by_sa40: typing.Callable[[], T_Result],
        wtfpl: typing.Callable[[], T_Result],
        ecl10: typing.Callable[[], T_Result],
        ecl20: typing.Callable[[], T_Result],
        eupl11: typing.Callable[[], T_Result],
        agpl30only: typing.Callable[[], T_Result],
        gpl20only: typing.Callable[[], T_Result],
        gpl30only: typing.Callable[[], T_Result],
        lgpl21only: typing.Callable[[], T_Result],
        lgpl30only: typing.Callable[[], T_Result],
        isc: typing.Callable[[], T_Result],
        lppl13c: typing.Callable[[], T_Result],
        ms_pl: typing.Callable[[], T_Result],
        mit: typing.Callable[[], T_Result],
        mpl20: typing.Callable[[], T_Result],
        osl30: typing.Callable[[], T_Result],
        postgre_sql: typing.Callable[[], T_Result],
        ofl11: typing.Callable[[], T_Result],
        ncsa: typing.Callable[[], T_Result],
        unlicense: typing.Callable[[], T_Result],
        zlib: typing.Callable[[], T_Result],
        o_db_l10: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SpaceLicense.AFL30:
            return afl30()
        if self is SpaceLicense.APACHE20:
            return apache20()
        if self is SpaceLicense.ARTISTIC20:
            return artistic20()
        if self is SpaceLicense.BSL10:
            return bsl10()
        if self is SpaceLicense.BSD2CLAUSE:
            return bsd2clause()
        if self is SpaceLicense.BSD3CLAUSE:
            return bsd3clause()
        if self is SpaceLicense.BSD3CLAUSE_CLEAR:
            return bsd3clause_clear()
        if self is SpaceLicense.CC010:
            return cc010()
        if self is SpaceLicense.CC_BY40:
            return cc_by40()
        if self is SpaceLicense.CC_BY_SA40:
            return cc_by_sa40()
        if self is SpaceLicense.WTFPL:
            return wtfpl()
        if self is SpaceLicense.ECL10:
            return ecl10()
        if self is SpaceLicense.ECL20:
            return ecl20()
        if self is SpaceLicense.EUPL11:
            return eupl11()
        if self is SpaceLicense.AGPL30ONLY:
            return agpl30only()
        if self is SpaceLicense.GPL20ONLY:
            return gpl20only()
        if self is SpaceLicense.GPL30ONLY:
            return gpl30only()
        if self is SpaceLicense.LGPL21ONLY:
            return lgpl21only()
        if self is SpaceLicense.LGPL30ONLY:
            return lgpl30only()
        if self is SpaceLicense.ISC:
            return isc()
        if self is SpaceLicense.LPPL13C:
            return lppl13c()
        if self is SpaceLicense.MS_PL:
            return ms_pl()
        if self is SpaceLicense.MIT:
            return mit()
        if self is SpaceLicense.MPL20:
            return mpl20()
        if self is SpaceLicense.OSL30:
            return osl30()
        if self is SpaceLicense.POSTGRE_SQL:
            return postgre_sql()
        if self is SpaceLicense.OFL11:
            return ofl11()
        if self is SpaceLicense.NCSA:
            return ncsa()
        if self is SpaceLicense.UNLICENSE:
            return unlicense()
        if self is SpaceLicense.ZLIB:
            return zlib()
        if self is SpaceLicense.O_DB_L10:
            return o_db_l10()
