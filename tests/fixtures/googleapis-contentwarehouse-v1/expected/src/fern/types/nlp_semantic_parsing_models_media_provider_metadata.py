

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSemanticParsingModelsMediaProviderMetadata(UniversalBaseModel):
    """
    Provider metadata associated with video.
    """

    deeplink_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deeplinkUrl"),
        pydantic.Field(
            alias="deeplinkUrl",
            description="URL like https://www.netflix.com/title/70305883 -- this is used as a deeplink to play the video.",
        ),
    ] = None
    """
    URL like https://www.netflix.com/title/70305883 -- this is used as a deeplink to play the video.
    """

    provider_mid: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="providerMid"),
        pydantic.Field(alias="providerMid", description="Provider MID."),
    ] = None
    """
    Provider MID.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
