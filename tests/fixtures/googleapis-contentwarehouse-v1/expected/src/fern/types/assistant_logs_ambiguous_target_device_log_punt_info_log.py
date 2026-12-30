

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantLogsAmbiguousTargetDeviceLogPuntInfoLog(UniversalBaseModel):
    """
    PuntInfoLog is used to log why devices get filtered out during media content playability check. It contains media excuse, provider mid and also index of devices filtered by them.
    """

    device_index: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="deviceIndex"),
        pydantic.Field(
            alias="deviceIndex",
            description="Index of devices that have the same punt info during playability check, i.e. same media_excuse and provider_mid.",
        ),
    ] = None
    """
    Index of devices that have the same punt info during playability check, i.e. same media_excuse and provider_mid.
    """

    media_excuse: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="mediaExcuse"),
        pydantic.Field(
            alias="mediaExcuse",
            description="Excuse for media action triggering. See: assistant/verticals/media/proto/media_excuse.proto.",
        ),
    ] = None
    """
    Excuse for media action triggering. See: assistant/verticals/media/proto/media_excuse.proto.
    """

    provider_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerMid"),
        pydantic.Field(
            alias="providerMid",
            description='Provider id that the excuse belongs to. This is the KG MID of the provider, e.g., "/m/09jcvs" for Youtube.',
        ),
    ] = None
    """
    Provider id that the excuse belongs to. This is the KG MID of the provider, e.g., "/m/09jcvs" for Youtube.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
