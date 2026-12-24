

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset import Asset


class Plugin(Asset):
    """
    Representation of a plugin asset.
    """

    has_scripts: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasScripts"),
        pydantic.Field(alias="hasScripts", description="Whether the plugin has scripts."),
    ] = None
    """
    Whether the plugin has scripts.
    """

    script_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="scriptCount"),
        pydantic.Field(alias="scriptCount", description="The number of scripts that are in the plugin."),
    ] = None
    """
    The number of scripts that are in the plugin.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
