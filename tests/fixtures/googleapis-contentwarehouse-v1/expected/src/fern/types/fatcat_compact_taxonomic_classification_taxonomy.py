

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FatcatCompactTaxonomicClassificationTaxonomy(enum.StrEnum):
    """
    Either taxonomy will be set, using the enum above, or taxonomy_name will be set (if the taxonomy is not one of the ones in the enum) - never both
    """

    VERTICALS = "VERTICALS"
    VERTICALS4 = "VERTICALS4"
    VERTICALS4GEO = "VERTICALS4_GEO"
    GEO = "GEO"
    PRODUCTS_SERVICES = "PRODUCTS_SERVICES"
    ICM_IM_AUDIENCES = "ICM_IM_AUDIENCES"
    ICM_IM_AUDIENCES_DEV = "ICM_IM_AUDIENCES_DEV"

    def visit(
        self,
        verticals: typing.Callable[[], T_Result],
        verticals4: typing.Callable[[], T_Result],
        verticals4geo: typing.Callable[[], T_Result],
        geo: typing.Callable[[], T_Result],
        products_services: typing.Callable[[], T_Result],
        icm_im_audiences: typing.Callable[[], T_Result],
        icm_im_audiences_dev: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FatcatCompactTaxonomicClassificationTaxonomy.VERTICALS:
            return verticals()
        if self is FatcatCompactTaxonomicClassificationTaxonomy.VERTICALS4:
            return verticals4()
        if self is FatcatCompactTaxonomicClassificationTaxonomy.VERTICALS4GEO:
            return verticals4geo()
        if self is FatcatCompactTaxonomicClassificationTaxonomy.GEO:
            return geo()
        if self is FatcatCompactTaxonomicClassificationTaxonomy.PRODUCTS_SERVICES:
            return products_services()
        if self is FatcatCompactTaxonomicClassificationTaxonomy.ICM_IM_AUDIENCES:
            return icm_im_audiences()
        if self is FatcatCompactTaxonomicClassificationTaxonomy.ICM_IM_AUDIENCES_DEV:
            return icm_im_audiences_dev()
