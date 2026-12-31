

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class App(UniversalBaseModel):
    id: int = pydantic.Field()
    """
    Apple track ID extracted from `/id<digits>/` in the App Store URL.
    """

    name: str
    bundle_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bundleId"), pydantic.Field(alias="bundleId")
    ] = None
    developer: typing.Optional[str] = None
    url: str
    privacy_policy_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="privacyPolicyUrl"), pydantic.Field(alias="privacyPolicyUrl")
    ] = None
    first_seen: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="firstSeen"),
        pydantic.Field(alias="firstSeen", description="Unix timestamp (ms) of first scrape."),
    ] = None
    """
    Unix timestamp (ms) of first scrape.
    """

    change_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="changeCount"),
        pydantic.Field(alias="changeCount", description="Unacknowledged change events. Drives the bell badge."),
    ]
    """
    Unacknowledged change events. Drives the bell badge.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
