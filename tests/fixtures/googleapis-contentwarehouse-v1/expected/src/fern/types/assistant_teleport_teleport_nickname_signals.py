

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_teleport_teleport_nickname_signals_install_info import (
    AssistantTeleportTeleportNicknameSignalsInstallInfo,
)
from .assistant_teleport_teleport_nickname_signals_nickname_tier import (
    AssistantTeleportTeleportNicknameSignalsNicknameTier,
)
from .assistant_teleport_teleport_nickname_signals_source import AssistantTeleportTeleportNicknameSignalsSource


class AssistantTeleportTeleportNicknameSignals(UniversalBaseModel):
    has_location_interpretation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasLocationInterpretation"),
        pydantic.Field(
            alias="hasLocationInterpretation",
            description='Whether the nickname could also refer to a location. For example, "walmart", "starbucks".',
        ),
    ] = None
    """
    Whether the nickname could also refer to a location. For example, "walmart", "starbucks".
    """

    install_info: typing_extensions.Annotated[
        typing.Optional[AssistantTeleportTeleportNicknameSignalsInstallInfo],
        FieldMetadata(alias="installInfo"),
        pydantic.Field(alias="installInfo", description="Indicates whether the user has the app installed."),
    ] = None
    """
    Indicates whether the user has the app installed.
    """

    is_generic: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isGeneric"),
        pydantic.Field(
            alias="isGeneric",
            description='True when the name is generic, i.e when it could refer to multiple packages from different developrs. For example, "mail" is considered a generic name (since it can refer to "gmail", "yahoo mail" etc.) but "facebook" although could refer to both "facebook" and "facebook lite" is not considered generic (both packages are from the same third party).',
        ),
    ] = None
    """
    True when the name is generic, i.e when it could refer to multiple packages from different developrs. For example, "mail" is considered a generic name (since it can refer to "gmail", "yahoo mail" etc.) but "facebook" although could refer to both "facebook" and "facebook lite" is not considered generic (both packages are from the same third party).
    """

    nickname_tier: typing_extensions.Annotated[
        typing.Optional[AssistantTeleportTeleportNicknameSignalsNicknameTier],
        FieldMetadata(alias="nicknameTier"),
        pydantic.Field(alias="nicknameTier", description="The tier of the nickname."),
    ] = None
    """
    The tier of the nickname.
    """

    source: typing.Optional[AssistantTeleportTeleportNicknameSignalsSource] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
