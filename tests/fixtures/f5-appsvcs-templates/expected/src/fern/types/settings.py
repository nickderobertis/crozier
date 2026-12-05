

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .settings_ipam_providers_item import SettingsIpamProvidersItem


class Settings(UniversalBaseModel):
    """
    current config for the FAST iApps LX
    """

    deleted_template_sets: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="deletedTemplateSets"),
        pydantic.Field(alias="deletedTemplateSets", description="Template Sets that have been deleted."),
    ] = None
    """
    Template Sets that have been deleted.
    """

    enable_ipam: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableIpam"),
        pydantic.Field(
            alias="enableIpam", description="Enable IPAM for Official F5 FAST Templates (Experimental/Beta)."
        ),
    ] = None
    """
    Enable IPAM for Official F5 FAST Templates (Experimental/Beta).
    """

    ipam_providers: typing_extensions.Annotated[
        typing.Optional[typing.List[SettingsIpamProvidersItem]],
        FieldMetadata(alias="ipamProviders"),
        pydantic.Field(alias="ipamProviders", description="IPAM Providers configuration (Experimental/Beta)."),
    ] = None
    """
    IPAM Providers configuration (Experimental/Beta).
    """

    disable_declaration_cache: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="disableDeclarationCache"),
        pydantic.Field(alias="disableDeclarationCache", description="Do not cache AS3 declarations."),
    ] = None
    """
    Do not cache AS3 declarations.
    """

    pending_tasks_max_number: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="pendingTasksMaxNumber"),
        pydantic.Field(
            alias="pendingTasksMaxNumber",
            description="Specifies max number of pending tasks which can be accepted by FAST. When max limit reached, FAST would return 503 error. This can be disabled by setting to 0.",
        ),
    ] = None
    """
    Specifies max number of pending tasks which can be accepted by FAST. When max limit reached, FAST would return 503 error. This can be disabled by setting to 0.
    """

    enable_telemetry: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable Telemetry Streaming related options in templates.
    """

    ts_ip_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tsIpAddress"),
        pydantic.Field(alias="tsIpAddress", description="Telemetry Service ip address."),
    ] = None
    """
    Telemetry Service ip address.
    """

    log_asm: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable ASM related options in templates.
    """

    log_afm: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Enable AFM related options in templates.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
