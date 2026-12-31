

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudCredentialFormat(enum.StrEnum):
    """
    Describes format of the cloud credential
    """

    AWS_ASSUME_ROLE = "aws_assume_role"
    AWS_SECRET_ACCESS = "aws_secret_access"
    AZURE_CERTIFICATE = "azure_certificate"
    AZURE_PASSWORD = "azure_password"
    GCP_CLOUD_ASSET = "gcp_cloud_asset"
    GCP_COMPUTE_ENGINE = "gcp_compute_engine"

    def visit(
        self,
        aws_assume_role: typing.Callable[[], T_Result],
        aws_secret_access: typing.Callable[[], T_Result],
        azure_certificate: typing.Callable[[], T_Result],
        azure_password: typing.Callable[[], T_Result],
        gcp_cloud_asset: typing.Callable[[], T_Result],
        gcp_compute_engine: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CloudCredentialFormat.AWS_ASSUME_ROLE:
            return aws_assume_role()
        if self is CloudCredentialFormat.AWS_SECRET_ACCESS:
            return aws_secret_access()
        if self is CloudCredentialFormat.AZURE_CERTIFICATE:
            return azure_certificate()
        if self is CloudCredentialFormat.AZURE_PASSWORD:
            return azure_password()
        if self is CloudCredentialFormat.GCP_CLOUD_ASSET:
            return gcp_cloud_asset()
        if self is CloudCredentialFormat.GCP_COMPUTE_ENGINE:
            return gcp_compute_engine()
