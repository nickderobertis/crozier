

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ae_insurance_consent_permission_codes import AeInsuranceConsentPermissionCodes
from .ae_insurance_consent_permissions_insurance_type import AeInsuranceConsentPermissionsInsuranceType


class AeInsuranceConsentPermissions(UniversalBaseModel):
    """
    The permissions codes available to TPPs. Codes are qualified by insurance type which allows multiple sets of permissions to be selected in each consent.
    """

    insurance_type: typing_extensions.Annotated[
        AeInsuranceConsentPermissionsInsuranceType,
        FieldMetadata(alias="InsuranceType"),
        pydantic.Field(alias="InsuranceType", description="The insurance sector to which the permissions relate."),
    ]
    """
    The insurance sector to which the permissions relate.
    """

    permissions: typing_extensions.Annotated[
        typing.List[AeInsuranceConsentPermissionCodes],
        FieldMetadata(alias="Permissions"),
        pydantic.Field(
            alias="Permissions",
            description="The data clusters requested by the TPP, based on agreement with the User. Data will be returned based on the selected permissions.",
        ),
    ]
    """
    The data clusters requested by the TPP, based on agreement with the User. Data will be returned based on the selected permissions.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
