

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CredentialConfigurationFormat(enum.StrEnum):
    JWT_VC_JSON = "jwt_vc_json"
    JWT_VC_JSON_LD = "jwt_vc_json-ld"
    LDP_VC = "ldp_vc"
    ISO_MSO_MDOC = "iso_mso_mdoc"

    def visit(
        self,
        jwt_vc_json: typing.Callable[[], T_Result],
        jwt_vc_json_ld: typing.Callable[[], T_Result],
        ldp_vc: typing.Callable[[], T_Result],
        iso_mso_mdoc: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CredentialConfigurationFormat.JWT_VC_JSON:
            return jwt_vc_json()
        if self is CredentialConfigurationFormat.JWT_VC_JSON_LD:
            return jwt_vc_json_ld()
        if self is CredentialConfigurationFormat.LDP_VC:
            return ldp_vc()
        if self is CredentialConfigurationFormat.ISO_MSO_MDOC:
            return iso_mso_mdoc()
