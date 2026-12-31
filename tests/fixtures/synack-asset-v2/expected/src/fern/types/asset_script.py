

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .base64data import Base64Data
from .script_role import ScriptRole
from .uid import Uid
from .updatable import Updatable


class AssetScript(Updatable):
    uid: typing.Optional[Uid] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Must be unique across all scripts owned by an asset.
    """

    script_role: typing_extensions.Annotated[
        typing.Optional[ScriptRole], FieldMetadata(alias="scriptRole"), pydantic.Field(alias="scriptRole")
    ] = None
    script_data: typing_extensions.Annotated[
        typing.Optional[Base64Data], FieldMetadata(alias="scriptData"), pydantic.Field(alias="scriptData")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
