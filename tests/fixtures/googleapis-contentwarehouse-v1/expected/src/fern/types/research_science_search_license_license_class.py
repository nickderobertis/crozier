

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchLicenseLicenseClass(enum.StrEnum):
    """
    A value from a controlled vocabulary that uniquely identifies a license. Unless this is set to LICENSE_CLASS_UNDEFINED_NO_MATCH or LICENSE_CLASS_UNDEFINED_CONTRADICTING_MATCHES other fields in this message should be empty.
    """

    LICENSE_CLASS_UNDEFINED_NO_MATCH = "LICENSE_CLASS_UNDEFINED_NO_MATCH"
    LICENSE_CLASS_UNDEFINED_CONTRADICTING_MATCHES = "LICENSE_CLASS_UNDEFINED_CONTRADICTING_MATCHES"
    LICENSE_CLASS_CC0V10 = "LICENSE_CLASS_CC0_V_1_0"
    LICENSE_CLASS_PDDL_V10 = "LICENSE_CLASS_PDDL_V_1_0"
    LICENSE_CLASS_CC_BY_V10 = "LICENSE_CLASS_CC_BY_V_1_0"
    LICENSE_CLASS_CC_BY_V20 = "LICENSE_CLASS_CC_BY_V_2_0"
    LICENSE_CLASS_CC_BY_V25 = "LICENSE_CLASS_CC_BY_V_2_5"
    LICENSE_CLASS_CC_BY_V30 = "LICENSE_CLASS_CC_BY_V_3_0"
    LICENSE_CLASS_CC_BY_V40 = "LICENSE_CLASS_CC_BY_V_4_0"
    LICENSE_CLASS_CC_BY_SA_V10 = "LICENSE_CLASS_CC_BY_SA_V_1_0"
    LICENSE_CLASS_CC_BY_SA_V20 = "LICENSE_CLASS_CC_BY_SA_V_2_0"
    LICENSE_CLASS_CC_BY_SA_V25 = "LICENSE_CLASS_CC_BY_SA_V_2_5"
    LICENSE_CLASS_CC_BY_SA_V30 = "LICENSE_CLASS_CC_BY_SA_V_3_0"
    LICENSE_CLASS_CC_BY_SA_V40 = "LICENSE_CLASS_CC_BY_SA_V_4_0"
    LICENSE_CLASS_CC_BY_NC_V10 = "LICENSE_CLASS_CC_BY_NC_V_1_0"
    LICENSE_CLASS_CC_BY_NC_V20 = "LICENSE_CLASS_CC_BY_NC_V_2_0"
    LICENSE_CLASS_CC_BY_NC_V25 = "LICENSE_CLASS_CC_BY_NC_V_2_5"
    LICENSE_CLASS_CC_BY_NC_V30 = "LICENSE_CLASS_CC_BY_NC_V_3_0"
    LICENSE_CLASS_CC_BY_NC_V40 = "LICENSE_CLASS_CC_BY_NC_V_4_0"
    LICENSE_CLASS_CC_BY_NC_SA_V10 = "LICENSE_CLASS_CC_BY_NC_SA_V_1_0"
    LICENSE_CLASS_CC_BY_NC_SA_V20 = "LICENSE_CLASS_CC_BY_NC_SA_V_2_0"
    LICENSE_CLASS_CC_BY_NC_SA_V25 = "LICENSE_CLASS_CC_BY_NC_SA_V_2_5"
    LICENSE_CLASS_CC_BY_NC_SA_V30 = "LICENSE_CLASS_CC_BY_NC_SA_V_3_0"
    LICENSE_CLASS_CC_BY_NC_SA_V40 = "LICENSE_CLASS_CC_BY_NC_SA_V_4_0"
    LICENSE_CLASS_CC_BY_ND_V10 = "LICENSE_CLASS_CC_BY_ND_V_1_0"
    LICENSE_CLASS_CC_BY_ND_V20 = "LICENSE_CLASS_CC_BY_ND_V_2_0"
    LICENSE_CLASS_CC_BY_ND_V25 = "LICENSE_CLASS_CC_BY_ND_V_2_5"
    LICENSE_CLASS_CC_BY_ND_V30 = "LICENSE_CLASS_CC_BY_ND_V_3_0"
    LICENSE_CLASS_CC_BY_ND_V40 = "LICENSE_CLASS_CC_BY_ND_V_4_0"
    LICENSE_CLASS_CC_BY_ND_NC_V10 = "LICENSE_CLASS_CC_BY_ND_NC_V_1_0"
    LICENSE_CLASS_CC_BY_NC_ND_V20 = "LICENSE_CLASS_CC_BY_NC_ND_V_2_0"
    LICENSE_CLASS_CC_BY_NC_ND_V25 = "LICENSE_CLASS_CC_BY_NC_ND_V_2_5"
    LICENSE_CLASS_CC_BY_NC_ND_V30 = "LICENSE_CLASS_CC_BY_NC_ND_V_3_0"
    LICENSE_CLASS_CC_BY_NC_ND_V40 = "LICENSE_CLASS_CC_BY_NC_ND_V_4_0"
    LICENSE_CLASS_CC_PDM_V10 = "LICENSE_CLASS_CC_PDM_V_1_0"
    LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V10 = "LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V_1_0"
    LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V20 = "LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V_2_0"
    LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V30 = "LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V_3_0"
    LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_CANADA_V20 = "LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_CANADA_V_2_0"
    LICENSE_CLASS_DL_DE_BY_V10 = "LICENSE_CLASS_DL_DE_BY_V_1_0"
    LICENSE_CLASS_DL_DE_BY_V20 = "LICENSE_CLASS_DL_DE_BY_V_2_0"
    LICENSE_CLASS_DL_DE_ZERO_V20 = "LICENSE_CLASS_DL_DE_ZERO_V_2_0"
    LICENSE_CLASS_LO_OL_V10 = "LICENSE_CLASS_LO_OL_V_1_0"
    LICENSE_CLASS_LO_OL_V20 = "LICENSE_CLASS_LO_OL_V_2_0"
    LICENSE_CLASS_US_PD_V10 = "LICENSE_CLASS_US_PD_V_1_0"
    LICENSE_CLASS_OCL_V10 = "LICENSE_CLASS_OCL_V_1_0"
    LICENSE_CLASS_ODC_PDDL_V10 = "LICENSE_CLASS_ODC_PDDL_V_1_0"
    LICENSE_CLASS_ODC_BY_V10 = "LICENSE_CLASS_ODC_BY_V_1_0"
    LICENSE_CLASS_ODC_ODBL_V10 = "LICENSE_CLASS_ODC_ODBL_V_1_0"
    LICENSE_CLASS_MIT_V10 = "LICENSE_CLASS_MIT_V_1_0"
    LICENSE_CLASS_APACHE_V20 = "LICENSE_CLASS_APACHE_V_2_0"

    def visit(
        self,
        license_class_undefined_no_match: typing.Callable[[], T_Result],
        license_class_undefined_contradicting_matches: typing.Callable[[], T_Result],
        license_class_cc0v10: typing.Callable[[], T_Result],
        license_class_pddl_v10: typing.Callable[[], T_Result],
        license_class_cc_by_v10: typing.Callable[[], T_Result],
        license_class_cc_by_v20: typing.Callable[[], T_Result],
        license_class_cc_by_v25: typing.Callable[[], T_Result],
        license_class_cc_by_v30: typing.Callable[[], T_Result],
        license_class_cc_by_v40: typing.Callable[[], T_Result],
        license_class_cc_by_sa_v10: typing.Callable[[], T_Result],
        license_class_cc_by_sa_v20: typing.Callable[[], T_Result],
        license_class_cc_by_sa_v25: typing.Callable[[], T_Result],
        license_class_cc_by_sa_v30: typing.Callable[[], T_Result],
        license_class_cc_by_sa_v40: typing.Callable[[], T_Result],
        license_class_cc_by_nc_v10: typing.Callable[[], T_Result],
        license_class_cc_by_nc_v20: typing.Callable[[], T_Result],
        license_class_cc_by_nc_v25: typing.Callable[[], T_Result],
        license_class_cc_by_nc_v30: typing.Callable[[], T_Result],
        license_class_cc_by_nc_v40: typing.Callable[[], T_Result],
        license_class_cc_by_nc_sa_v10: typing.Callable[[], T_Result],
        license_class_cc_by_nc_sa_v20: typing.Callable[[], T_Result],
        license_class_cc_by_nc_sa_v25: typing.Callable[[], T_Result],
        license_class_cc_by_nc_sa_v30: typing.Callable[[], T_Result],
        license_class_cc_by_nc_sa_v40: typing.Callable[[], T_Result],
        license_class_cc_by_nd_v10: typing.Callable[[], T_Result],
        license_class_cc_by_nd_v20: typing.Callable[[], T_Result],
        license_class_cc_by_nd_v25: typing.Callable[[], T_Result],
        license_class_cc_by_nd_v30: typing.Callable[[], T_Result],
        license_class_cc_by_nd_v40: typing.Callable[[], T_Result],
        license_class_cc_by_nd_nc_v10: typing.Callable[[], T_Result],
        license_class_cc_by_nc_nd_v20: typing.Callable[[], T_Result],
        license_class_cc_by_nc_nd_v25: typing.Callable[[], T_Result],
        license_class_cc_by_nc_nd_v30: typing.Callable[[], T_Result],
        license_class_cc_by_nc_nd_v40: typing.Callable[[], T_Result],
        license_class_cc_pdm_v10: typing.Callable[[], T_Result],
        license_class_open_government_license_v10: typing.Callable[[], T_Result],
        license_class_open_government_license_v20: typing.Callable[[], T_Result],
        license_class_open_government_license_v30: typing.Callable[[], T_Result],
        license_class_open_government_license_canada_v20: typing.Callable[[], T_Result],
        license_class_dl_de_by_v10: typing.Callable[[], T_Result],
        license_class_dl_de_by_v20: typing.Callable[[], T_Result],
        license_class_dl_de_zero_v20: typing.Callable[[], T_Result],
        license_class_lo_ol_v10: typing.Callable[[], T_Result],
        license_class_lo_ol_v20: typing.Callable[[], T_Result],
        license_class_us_pd_v10: typing.Callable[[], T_Result],
        license_class_ocl_v10: typing.Callable[[], T_Result],
        license_class_odc_pddl_v10: typing.Callable[[], T_Result],
        license_class_odc_by_v10: typing.Callable[[], T_Result],
        license_class_odc_odbl_v10: typing.Callable[[], T_Result],
        license_class_mit_v10: typing.Callable[[], T_Result],
        license_class_apache_v20: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_UNDEFINED_NO_MATCH:
            return license_class_undefined_no_match()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_UNDEFINED_CONTRADICTING_MATCHES:
            return license_class_undefined_contradicting_matches()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC0V10:
            return license_class_cc0v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_PDDL_V10:
            return license_class_pddl_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_V10:
            return license_class_cc_by_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_V20:
            return license_class_cc_by_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_V25:
            return license_class_cc_by_v25()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_V30:
            return license_class_cc_by_v30()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_V40:
            return license_class_cc_by_v40()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_SA_V10:
            return license_class_cc_by_sa_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_SA_V20:
            return license_class_cc_by_sa_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_SA_V25:
            return license_class_cc_by_sa_v25()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_SA_V30:
            return license_class_cc_by_sa_v30()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_SA_V40:
            return license_class_cc_by_sa_v40()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_V10:
            return license_class_cc_by_nc_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_V20:
            return license_class_cc_by_nc_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_V25:
            return license_class_cc_by_nc_v25()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_V30:
            return license_class_cc_by_nc_v30()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_V40:
            return license_class_cc_by_nc_v40()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_SA_V10:
            return license_class_cc_by_nc_sa_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_SA_V20:
            return license_class_cc_by_nc_sa_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_SA_V25:
            return license_class_cc_by_nc_sa_v25()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_SA_V30:
            return license_class_cc_by_nc_sa_v30()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_SA_V40:
            return license_class_cc_by_nc_sa_v40()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_ND_V10:
            return license_class_cc_by_nd_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_ND_V20:
            return license_class_cc_by_nd_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_ND_V25:
            return license_class_cc_by_nd_v25()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_ND_V30:
            return license_class_cc_by_nd_v30()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_ND_V40:
            return license_class_cc_by_nd_v40()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_ND_NC_V10:
            return license_class_cc_by_nd_nc_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_ND_V20:
            return license_class_cc_by_nc_nd_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_ND_V25:
            return license_class_cc_by_nc_nd_v25()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_ND_V30:
            return license_class_cc_by_nc_nd_v30()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_BY_NC_ND_V40:
            return license_class_cc_by_nc_nd_v40()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_CC_PDM_V10:
            return license_class_cc_pdm_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V10:
            return license_class_open_government_license_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V20:
            return license_class_open_government_license_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_V30:
            return license_class_open_government_license_v30()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_OPEN_GOVERNMENT_LICENSE_CANADA_V20:
            return license_class_open_government_license_canada_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_DL_DE_BY_V10:
            return license_class_dl_de_by_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_DL_DE_BY_V20:
            return license_class_dl_de_by_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_DL_DE_ZERO_V20:
            return license_class_dl_de_zero_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_LO_OL_V10:
            return license_class_lo_ol_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_LO_OL_V20:
            return license_class_lo_ol_v20()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_US_PD_V10:
            return license_class_us_pd_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_OCL_V10:
            return license_class_ocl_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_ODC_PDDL_V10:
            return license_class_odc_pddl_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_ODC_BY_V10:
            return license_class_odc_by_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_ODC_ODBL_V10:
            return license_class_odc_odbl_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_MIT_V10:
            return license_class_mit_v10()
        if self is ResearchScienceSearchLicenseLicenseClass.LICENSE_CLASS_APACHE_V20:
            return license_class_apache_v20()
