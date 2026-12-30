

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .command import Command
from .disco import Disco
from .error import Error
from .extdisco import Extdisco
from .from_ import From
from .gateway import Gateway
from .id import Id
from .iq_type import IqType
from .items import Items
from .lang import Lang
from .lastactivity import Lastactivity
from .payload import Payload
from .ping import Ping
from .register import Register
from .stats import Stats
from .to import To
from .upload_request import UploadRequest
from .upload_slot import UploadSlot
from .version import Version


class Iq(UniversalBaseModel):
    type: typing.Optional[IqType] = None
    to: typing.Optional[To] = None
    from_: typing_extensions.Annotated[
        typing.Optional[From], FieldMetadata(alias="from"), pydantic.Field(alias="from")
    ] = None
    id: typing.Optional[Id] = None
    lang: typing.Optional[Lang] = None
    ping: typing.Optional[Ping] = None
    version: typing.Optional[Version] = None
    lastactivity: typing.Optional[Lastactivity] = None
    disco: typing.Optional[Disco] = None
    items: typing.Optional[Items] = None
    command: typing.Optional[Command] = None
    stats: typing.Optional[Stats] = None
    payload: typing.Optional[Payload] = None
    gateway: typing.Optional[Gateway] = None
    register: typing.Optional[Register] = None
    extdisco: typing.Optional[Extdisco] = None
    upload_request: typing.Optional[UploadRequest] = None
    upload_slot: typing.Optional[UploadSlot] = None
    error: typing.Optional[Error] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
