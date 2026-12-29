

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .basics import Basics
from .certificate import Certificate
from .education_entry import EducationEntry
from .language import Language
from .skill import Skill
from .work_entry import WorkEntry


class MasterProfile(UniversalBaseModel):
    basics: Basics
    certificates: typing.Optional[typing.List[Certificate]] = None
    education: typing.Optional[typing.List[EducationEntry]] = None
    languages: typing.Optional[typing.List[Language]] = None
    schema_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="schemaVersion"), pydantic.Field(alias="schemaVersion")
    ]
    skills: typing.Optional[typing.List[Skill]] = None
    work: typing.Optional[typing.List[WorkEntry]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
