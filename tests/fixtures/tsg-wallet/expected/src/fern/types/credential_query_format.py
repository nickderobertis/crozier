

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CredentialQueryFormat(enum.StrEnum):
    """
    Credential format identifier
    """

    JWT_VC_JSON = "jwt_vc_json"
    LDP_VC = "ldp_vc"
    DC_SD_JWT = "dc+sd-jwt"
    MSO_MDOC = "mso_mdoc"

    def visit(
        self,
        jwt_vc_json: typing.Callable[[], T_Result],
        ldp_vc: typing.Callable[[], T_Result],
        dc_sd_jwt: typing.Callable[[], T_Result],
        mso_mdoc: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CredentialQueryFormat.JWT_VC_JSON:
            return jwt_vc_json()
        if self is CredentialQueryFormat.LDP_VC:
            return ldp_vc()
        if self is CredentialQueryFormat.DC_SD_JWT:
            return dc_sd_jwt()
        if self is CredentialQueryFormat.MSO_MDOC:
            return mso_mdoc()
