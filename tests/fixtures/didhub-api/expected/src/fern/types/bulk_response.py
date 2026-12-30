

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .affiliation import Affiliation
from .alter import Alter
from .bulk_response_deleted import BulkResponseDeleted
from .relationship import Relationship
from .subsystem import Subsystem
from .user import User


class BulkResponse(UniversalBaseModel):
    alters: typing.Optional[typing.List[Alter]] = None
    users: typing.Optional[typing.List[User]] = None
    relationships: typing.Optional[typing.List[Relationship]] = None
    affiliations: typing.Optional[typing.List[Affiliation]] = None
    subsystems: typing.Optional[typing.List[Subsystem]] = None
    deleted: typing.Optional[BulkResponseDeleted] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
