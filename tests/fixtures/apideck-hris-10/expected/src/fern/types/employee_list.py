

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .created_at import CreatedAt
from .first_name import FirstName
from .id import Id
from .last_name import LastName
from .updated_at import UpdatedAt


class EmployeeList(UniversalBaseModel):
    created_at: typing.Optional[CreatedAt] = None
    first_name: typing.Optional[FirstName] = None
    id: typing.Optional[Id] = None
    last_name: typing.Optional[LastName] = None
    updated_at: typing.Optional[UpdatedAt] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
