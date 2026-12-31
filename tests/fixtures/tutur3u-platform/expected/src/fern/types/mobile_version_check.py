

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mobile_version_check_platform import MobileVersionCheckPlatform
from .mobile_version_check_status import MobileVersionCheckStatus


class MobileVersionCheck(UniversalBaseModel):
    platform: MobileVersionCheckPlatform
    current_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="currentVersion"), pydantic.Field(alias="currentVersion")
    ]
    effective_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="effectiveVersion"), pydantic.Field(alias="effectiveVersion")
    ] = None
    minimum_version: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="minimumVersion"), pydantic.Field(alias="minimumVersion")
    ] = None
    otp_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="otpEnabled"), pydantic.Field(alias="otpEnabled")
    ]
    store_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="storeUrl"), pydantic.Field(alias="storeUrl")
    ] = None
    status: MobileVersionCheckStatus
    should_update: typing_extensions.Annotated[
        bool, FieldMetadata(alias="shouldUpdate"), pydantic.Field(alias="shouldUpdate")
    ]
    requires_update: typing_extensions.Annotated[
        bool, FieldMetadata(alias="requiresUpdate"), pydantic.Field(alias="requiresUpdate")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
