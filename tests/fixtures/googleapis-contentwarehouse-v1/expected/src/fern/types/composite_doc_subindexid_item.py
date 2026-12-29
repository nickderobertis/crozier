

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompositeDocSubindexidItem(enum.StrEnum):
    LTG_CANDIDATE = "LTG_CANDIDATE"
    NOSUBINDEX = "NOSUBINDEX"
    BASE = "BASE"
    CSEINDEX_EXTENDED = "CSEINDEX_EXTENDED"
    DAILY = "DAILY"
    TIMBIT_PROTECTED = "TIMBIT_PROTECTED"
    LANDFILL1 = "LANDFILL1"
    LANDFILL2 = "LANDFILL2"
    LANDFILL3 = "LANDFILL3"
    LANDFILL_BLOGSEARCH = "LANDFILL_BLOGSEARCH"
    LANDFILL_SOCIAL = "LANDFILL_SOCIAL"
    INSTANT = "INSTANT"
    UNIFIED_LANDFILL = "UNIFIED_LANDFILL"
    BLOGSEARCH_DYNAMIC_ASSIMILATED = "BLOGSEARCH_DYNAMIC_ASSIMILATED"
    BLOGSEARCH_EXTENDED = "BLOGSEARCH_EXTENDED"
    MOFFETT = "MOFFETT"
    UNSELECTED_DOCUMENTS = "UNSELECTED_DOCUMENTS"
    AQUARIUS = "AQUARIUS"
    WEBSEARCH_FRESH = "WEBSEARCH_FRESH"
    WEBSEARCH1 = "WEBSEARCH1"
    WEBSEARCH2 = "WEBSEARCH2"
    WEBSEARCH3 = "WEBSEARCH3"
    UNIFIED_ZEPPELIN_HIGH_QUALITY = "UNIFIED_ZEPPELIN_HIGH_QUALITY"
    ASIANREGIONAL = "ASIANREGIONAL"
    EMEAREGIONAL = "EMEAREGIONAL"
    CSEINDEX = "CSEINDEX"
    BASEREGIONAL = "BASEREGIONAL"
    BLACKHOLE = "BLACKHOLE"
    XBASE = "XBASE"
    FRESHBASE = "FRESHBASE"
    XASIANREGIONAL = "XASIANREGIONAL"
    XEMEAREGIONAL = "XEMEAREGIONAL"
    XBASEREGIONAL = "XBASEREGIONAL"
    BLIMPIE = "BLIMPIE"
    BLIMPIEPP = "BLIMPIEPP"
    GOODYEAR = "GOODYEAR"
    GOODYEARPP = "GOODYEARPP"
    QUASAR = "QUASAR"
    ZEPPELIN1 = "ZEPPELIN1"
    ZEPPELIN2 = "ZEPPELIN2"
    ZEPPELIN3 = "ZEPPELIN3"
    ZEPPELIN_STAGING = "ZEPPELIN_STAGING"
    PULSAR = "PULSAR"
    TIMBIT = "TIMBIT"
    LANDFILL_CSE = "LANDFILL_CSE"
    UNIFIED_ZEPPELIN = "UNIFIED_ZEPPELIN"

    def visit(
        self,
        ltg_candidate: typing.Callable[[], T_Result],
        nosubindex: typing.Callable[[], T_Result],
        base: typing.Callable[[], T_Result],
        cseindex_extended: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
        timbit_protected: typing.Callable[[], T_Result],
        landfill1: typing.Callable[[], T_Result],
        landfill2: typing.Callable[[], T_Result],
        landfill3: typing.Callable[[], T_Result],
        landfill_blogsearch: typing.Callable[[], T_Result],
        landfill_social: typing.Callable[[], T_Result],
        instant: typing.Callable[[], T_Result],
        unified_landfill: typing.Callable[[], T_Result],
        blogsearch_dynamic_assimilated: typing.Callable[[], T_Result],
        blogsearch_extended: typing.Callable[[], T_Result],
        moffett: typing.Callable[[], T_Result],
        unselected_documents: typing.Callable[[], T_Result],
        aquarius: typing.Callable[[], T_Result],
        websearch_fresh: typing.Callable[[], T_Result],
        websearch1: typing.Callable[[], T_Result],
        websearch2: typing.Callable[[], T_Result],
        websearch3: typing.Callable[[], T_Result],
        unified_zeppelin_high_quality: typing.Callable[[], T_Result],
        asianregional: typing.Callable[[], T_Result],
        emearegional: typing.Callable[[], T_Result],
        cseindex: typing.Callable[[], T_Result],
        baseregional: typing.Callable[[], T_Result],
        blackhole: typing.Callable[[], T_Result],
        xbase: typing.Callable[[], T_Result],
        freshbase: typing.Callable[[], T_Result],
        xasianregional: typing.Callable[[], T_Result],
        xemearegional: typing.Callable[[], T_Result],
        xbaseregional: typing.Callable[[], T_Result],
        blimpie: typing.Callable[[], T_Result],
        blimpiepp: typing.Callable[[], T_Result],
        goodyear: typing.Callable[[], T_Result],
        goodyearpp: typing.Callable[[], T_Result],
        quasar: typing.Callable[[], T_Result],
        zeppelin1: typing.Callable[[], T_Result],
        zeppelin2: typing.Callable[[], T_Result],
        zeppelin3: typing.Callable[[], T_Result],
        zeppelin_staging: typing.Callable[[], T_Result],
        pulsar: typing.Callable[[], T_Result],
        timbit: typing.Callable[[], T_Result],
        landfill_cse: typing.Callable[[], T_Result],
        unified_zeppelin: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CompositeDocSubindexidItem.LTG_CANDIDATE:
            return ltg_candidate()
        if self is CompositeDocSubindexidItem.NOSUBINDEX:
            return nosubindex()
        if self is CompositeDocSubindexidItem.BASE:
            return base()
        if self is CompositeDocSubindexidItem.CSEINDEX_EXTENDED:
            return cseindex_extended()
        if self is CompositeDocSubindexidItem.DAILY:
            return daily()
        if self is CompositeDocSubindexidItem.TIMBIT_PROTECTED:
            return timbit_protected()
        if self is CompositeDocSubindexidItem.LANDFILL1:
            return landfill1()
        if self is CompositeDocSubindexidItem.LANDFILL2:
            return landfill2()
        if self is CompositeDocSubindexidItem.LANDFILL3:
            return landfill3()
        if self is CompositeDocSubindexidItem.LANDFILL_BLOGSEARCH:
            return landfill_blogsearch()
        if self is CompositeDocSubindexidItem.LANDFILL_SOCIAL:
            return landfill_social()
        if self is CompositeDocSubindexidItem.INSTANT:
            return instant()
        if self is CompositeDocSubindexidItem.UNIFIED_LANDFILL:
            return unified_landfill()
        if self is CompositeDocSubindexidItem.BLOGSEARCH_DYNAMIC_ASSIMILATED:
            return blogsearch_dynamic_assimilated()
        if self is CompositeDocSubindexidItem.BLOGSEARCH_EXTENDED:
            return blogsearch_extended()
        if self is CompositeDocSubindexidItem.MOFFETT:
            return moffett()
        if self is CompositeDocSubindexidItem.UNSELECTED_DOCUMENTS:
            return unselected_documents()
        if self is CompositeDocSubindexidItem.AQUARIUS:
            return aquarius()
        if self is CompositeDocSubindexidItem.WEBSEARCH_FRESH:
            return websearch_fresh()
        if self is CompositeDocSubindexidItem.WEBSEARCH1:
            return websearch1()
        if self is CompositeDocSubindexidItem.WEBSEARCH2:
            return websearch2()
        if self is CompositeDocSubindexidItem.WEBSEARCH3:
            return websearch3()
        if self is CompositeDocSubindexidItem.UNIFIED_ZEPPELIN_HIGH_QUALITY:
            return unified_zeppelin_high_quality()
        if self is CompositeDocSubindexidItem.ASIANREGIONAL:
            return asianregional()
        if self is CompositeDocSubindexidItem.EMEAREGIONAL:
            return emearegional()
        if self is CompositeDocSubindexidItem.CSEINDEX:
            return cseindex()
        if self is CompositeDocSubindexidItem.BASEREGIONAL:
            return baseregional()
        if self is CompositeDocSubindexidItem.BLACKHOLE:
            return blackhole()
        if self is CompositeDocSubindexidItem.XBASE:
            return xbase()
        if self is CompositeDocSubindexidItem.FRESHBASE:
            return freshbase()
        if self is CompositeDocSubindexidItem.XASIANREGIONAL:
            return xasianregional()
        if self is CompositeDocSubindexidItem.XEMEAREGIONAL:
            return xemearegional()
        if self is CompositeDocSubindexidItem.XBASEREGIONAL:
            return xbaseregional()
        if self is CompositeDocSubindexidItem.BLIMPIE:
            return blimpie()
        if self is CompositeDocSubindexidItem.BLIMPIEPP:
            return blimpiepp()
        if self is CompositeDocSubindexidItem.GOODYEAR:
            return goodyear()
        if self is CompositeDocSubindexidItem.GOODYEARPP:
            return goodyearpp()
        if self is CompositeDocSubindexidItem.QUASAR:
            return quasar()
        if self is CompositeDocSubindexidItem.ZEPPELIN1:
            return zeppelin1()
        if self is CompositeDocSubindexidItem.ZEPPELIN2:
            return zeppelin2()
        if self is CompositeDocSubindexidItem.ZEPPELIN3:
            return zeppelin3()
        if self is CompositeDocSubindexidItem.ZEPPELIN_STAGING:
            return zeppelin_staging()
        if self is CompositeDocSubindexidItem.PULSAR:
            return pulsar()
        if self is CompositeDocSubindexidItem.TIMBIT:
            return timbit()
        if self is CompositeDocSubindexidItem.LANDFILL_CSE:
            return landfill_cse()
        if self is CompositeDocSubindexidItem.UNIFIED_ZEPPELIN:
            return unified_zeppelin()
