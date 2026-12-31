

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentExportType(enum.StrEnum):
    ARMADA = "armada"
    AWS_BATCH = "aws_batch"
    EX_PANDA = "ex_panda"
    FORINTSOFT = "forintsoft"
    HESSYN = "hessyn"
    IMA = "ima"
    INFOTEKA = "infoteka"
    KULCS_KONYV = "kulcs_konyv"
    MAXITAX = "maxitax"
    NAGY_MACHINATOR = "nagy_machinator"
    NAV_PTGSZLAH = "nav_ptgszlah"
    NAV_STATUS = "nav_status"
    NAV_XML = "nav_xml"
    NAV_XML_ALIAS = "nav_xml_alias"
    NOVITAX = "novitax"
    PROFORMA_OUTSTANDING = "proforma_outstanding"
    RELAX = "relax"
    RLB = "rlb"
    RLB60 = "rlb60"
    RLB_DOUBLE_ENTRY = "rlb_double_entry"
    SIMPLE_CSV = "simple_csv"
    SIMPLE_EXCEL = "simple_excel"
    SIMPLE_EXCEL_ITEMS = "simple_excel_items"
    TENSOFT = "tensoft"
    TENSOFT29DOT65 = "tensoft_29_dot_65"

    def visit(
        self,
        armada: typing.Callable[[], T_Result],
        aws_batch: typing.Callable[[], T_Result],
        ex_panda: typing.Callable[[], T_Result],
        forintsoft: typing.Callable[[], T_Result],
        hessyn: typing.Callable[[], T_Result],
        ima: typing.Callable[[], T_Result],
        infoteka: typing.Callable[[], T_Result],
        kulcs_konyv: typing.Callable[[], T_Result],
        maxitax: typing.Callable[[], T_Result],
        nagy_machinator: typing.Callable[[], T_Result],
        nav_ptgszlah: typing.Callable[[], T_Result],
        nav_status: typing.Callable[[], T_Result],
        nav_xml: typing.Callable[[], T_Result],
        nav_xml_alias: typing.Callable[[], T_Result],
        novitax: typing.Callable[[], T_Result],
        proforma_outstanding: typing.Callable[[], T_Result],
        relax: typing.Callable[[], T_Result],
        rlb: typing.Callable[[], T_Result],
        rlb60: typing.Callable[[], T_Result],
        rlb_double_entry: typing.Callable[[], T_Result],
        simple_csv: typing.Callable[[], T_Result],
        simple_excel: typing.Callable[[], T_Result],
        simple_excel_items: typing.Callable[[], T_Result],
        tensoft: typing.Callable[[], T_Result],
        tensoft29dot65: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DocumentExportType.ARMADA:
            return armada()
        if self is DocumentExportType.AWS_BATCH:
            return aws_batch()
        if self is DocumentExportType.EX_PANDA:
            return ex_panda()
        if self is DocumentExportType.FORINTSOFT:
            return forintsoft()
        if self is DocumentExportType.HESSYN:
            return hessyn()
        if self is DocumentExportType.IMA:
            return ima()
        if self is DocumentExportType.INFOTEKA:
            return infoteka()
        if self is DocumentExportType.KULCS_KONYV:
            return kulcs_konyv()
        if self is DocumentExportType.MAXITAX:
            return maxitax()
        if self is DocumentExportType.NAGY_MACHINATOR:
            return nagy_machinator()
        if self is DocumentExportType.NAV_PTGSZLAH:
            return nav_ptgszlah()
        if self is DocumentExportType.NAV_STATUS:
            return nav_status()
        if self is DocumentExportType.NAV_XML:
            return nav_xml()
        if self is DocumentExportType.NAV_XML_ALIAS:
            return nav_xml_alias()
        if self is DocumentExportType.NOVITAX:
            return novitax()
        if self is DocumentExportType.PROFORMA_OUTSTANDING:
            return proforma_outstanding()
        if self is DocumentExportType.RELAX:
            return relax()
        if self is DocumentExportType.RLB:
            return rlb()
        if self is DocumentExportType.RLB60:
            return rlb60()
        if self is DocumentExportType.RLB_DOUBLE_ENTRY:
            return rlb_double_entry()
        if self is DocumentExportType.SIMPLE_CSV:
            return simple_csv()
        if self is DocumentExportType.SIMPLE_EXCEL:
            return simple_excel()
        if self is DocumentExportType.SIMPLE_EXCEL_ITEMS:
            return simple_excel_items()
        if self is DocumentExportType.TENSOFT:
            return tensoft()
        if self is DocumentExportType.TENSOFT29DOT65:
            return tensoft29dot65()
