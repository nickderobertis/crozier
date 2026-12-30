

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .caps import Caps
from .delay import Delay
from .error import Error
from .from_ import From
from .id import Id
from .idle_since import IdleSince
from .lang import Lang
from .muc import Muc
from .nick import Nick
from .presence_type import PresenceType
from .priority import Priority
from .show import Show
from .status import Status
from .to import To
from .vcard_update import VcardUpdate


class Presence(UniversalBaseModel):
    type: typing.Optional[PresenceType] = None
    to: typing.Optional[To] = None
    from_: typing_extensions.Annotated[
        typing.Optional[From], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    id: typing.Optional[Id] = None
    lang: typing.Optional[Lang] = None
    show: typing.Optional[Show] = None
    status: typing.Optional[Status] = None
    priority: typing.Optional[Priority] = None
    caps: typing.Optional[Caps] = None
    nick: typing.Optional[Nick] = None
    delay: typing.Optional[Delay] = None
    vcard_update: typing.Optional[VcardUpdate] = None
    idle_since: typing.Optional[IdleSince] = None
    muc: typing.Optional[Muc] = None
    error: typing.Optional[Error] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
