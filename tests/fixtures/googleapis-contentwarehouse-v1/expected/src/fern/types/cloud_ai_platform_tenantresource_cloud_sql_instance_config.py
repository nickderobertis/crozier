

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CloudAiPlatformTenantresourceCloudSqlInstanceConfig(UniversalBaseModel):
    """
    The identity to configure a CloudSQL instance provisioned via SLM Terraform.
    """

    cloud_sql_instance_connection_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cloudSqlInstanceConnectionName"),
        pydantic.Field(
            alias="cloudSqlInstanceConnectionName", description="Output only. The CloudSQL instance connection name."
        ),
    ] = None
    """
    Output only. The CloudSQL instance connection name.
    """

    cloud_sql_instance_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="cloudSqlInstanceName"),
        pydantic.Field(
            alias="cloudSqlInstanceName",
            description="Input/Output [Optional]. The CloudSQL instance name within SLM instance. If not set, a random UUIC will be generated as instance name.",
        ),
    ] = None
    """
    Input/Output [Optional]. The CloudSQL instance name within SLM instance. If not set, a random UUIC will be generated as instance name.
    """

    kms_key_reference: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="kmsKeyReference"),
        pydantic.Field(
            alias="kmsKeyReference",
            description="Input [Optional]. The KMS key name or the KMS grant name used for CMEK encryption. Only set this field when provisioning new CloudSQL instances. For existing CloudSQL instances, this field will be ignored because CMEK re-encryption is not supported.",
        ),
    ] = None
    """
    Input [Optional]. The KMS key name or the KMS grant name used for CMEK encryption. Only set this field when provisioning new CloudSQL instances. For existing CloudSQL instances, this field will be ignored because CMEK re-encryption is not supported.
    """

    mdb_roles_for_corp_access: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="mdbRolesForCorpAccess"),
        pydantic.Field(
            alias="mdbRolesForCorpAccess",
            description="Input [Optional]. MDB roles for corp access to CloudSQL instance.",
        ),
    ] = None
    """
    Input [Optional]. MDB roles for corp access to CloudSQL instance.
    """

    slm_instance_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="slmInstanceName"),
        pydantic.Field(alias="slmInstanceName", description="Output only. The SLM instance's full resource name."),
    ] = None
    """
    Output only. The SLM instance's full resource name.
    """

    slm_instance_template: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="slmInstanceTemplate"),
        pydantic.Field(
            alias="slmInstanceTemplate",
            description="Input [Required]. The SLM instance template to provision CloudSQL.",
        ),
    ] = None
    """
    Input [Required]. The SLM instance template to provision CloudSQL.
    """

    slm_instance_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="slmInstanceType"),
        pydantic.Field(
            alias="slmInstanceType", description="Input [Required]. The SLM instance type to provision CloudSQL."
        ),
    ] = None
    """
    Input [Required]. The SLM instance type to provision CloudSQL.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
