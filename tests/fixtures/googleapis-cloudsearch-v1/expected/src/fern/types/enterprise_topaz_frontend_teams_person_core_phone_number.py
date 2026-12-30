

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .enterprise_topaz_frontend_teams_person_core_phone_number_type import (
    EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType,
)
from .safe_url_proto import SafeUrlProto


class EnterpriseTopazFrontendTeamsPersonCorePhoneNumber(UniversalBaseModel):
    phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(
            alias="phoneNumber", description="Phone number in no particular format (as comes from the Focus profile)."
        ),
    ] = None
    """
    Phone number in no particular format (as comes from the Focus profile).
    """

    phone_url: typing_extensions.Annotated[
        typing.Optional[SafeUrlProto],
        FieldMetadata(alias="phoneUrl"),
        pydantic.Field(alias="phoneUrl", description="Phone number URL"),
    ] = None
    """
    Phone number URL
    """

    type: typing.Optional[EnterpriseTopazFrontendTeamsPersonCorePhoneNumberType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
