

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsMarketplaceDisclosure(UniversalBaseModel):
    confirmed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if the user has confirmed the marketplace disclosure.
    """

    timestamp_ms: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timestampMs"),
        pydantic.Field(alias="timestampMs", description="The time user confirmed the marketplace disclosure."),
    ] = None
    """
    The time user confirmed the marketplace disclosure.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
