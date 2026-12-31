

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .days import Days
from .person import Person


class Employee(UniversalBaseModel):
    department: str
    dependents: typing.List[Person] = pydantic.Field()
    """
    
    """

    hired_at: typing_extensions.Annotated[str, FieldMetadata(alias="hiredAt"), pydantic.Field(alias="hiredAt")]
    joining_day: typing_extensions.Annotated[
        Days, FieldMetadata(alias="joiningDay"), pydantic.Field(alias="joiningDay")
    ]
    salary: int
    working_days: typing_extensions.Annotated[
        typing.List[Days], FieldMetadata(alias="workingDays"), pydantic.Field(alias="workingDays", description="")
    ]
    """
    
    """

    boss: typing.Optional[Person] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
