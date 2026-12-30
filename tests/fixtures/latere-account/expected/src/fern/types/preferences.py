

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .bookmarks import Bookmarks
from .data_preferences import DataPreferences
from .instructions import Instructions
from .network import Network
from .pins import Pins
from .profile import Profile
from .sharing import Sharing


class Preferences(UniversalBaseModel):
    bookmarks: typing.Optional[Bookmarks] = None
    data: typing.Optional[DataPreferences] = None
    instructions: Instructions
    network: Network
    pins: typing.Optional[Pins] = None
    profile: Profile
    sharing: Sharing

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
