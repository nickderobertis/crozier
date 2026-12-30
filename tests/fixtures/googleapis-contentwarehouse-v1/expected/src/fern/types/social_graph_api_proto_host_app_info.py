

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SocialGraphApiProtoHostAppInfo(UniversalBaseModel):
    host_app_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hostAppName"),
        pydantic.Field(
            alias="hostAppName",
            description="This string will represent the info for the host app to the Companion sidebar",
        ),
    ] = None
    """
    This string will represent the info for the host app to the Companion sidebar
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
