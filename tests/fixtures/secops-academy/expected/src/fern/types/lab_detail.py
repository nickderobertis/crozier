

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .activity import Activity
from .lab_detail_difficulty import LabDetailDifficulty
from .vulnerability import Vulnerability


class LabDetail(UniversalBaseModel):
    id: typing.Optional[str] = None
    title: typing.Optional[str] = None
    description: typing.Optional[str] = None
    category: typing.Optional[str] = None
    owasp_ref: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="owaspRef"), pydantic.Field(alias="owaspRef")
    ] = None
    difficulty: typing.Optional[LabDetailDifficulty] = None
    points: typing.Optional[int] = None
    theory: typing.Optional[str] = pydantic.Field(default=None)
    """
    Explicación teórica breve sobre la vulnerabilidad.
    """

    vulnerable_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="vulnerableCode"),
        pydantic.Field(alias="vulnerableCode", description="Fragmento de código vulnerable para análisis."),
    ] = None
    """
    Fragmento de código vulnerable para análisis.
    """

    vulnerability: typing.Optional[Vulnerability] = None
    activities: typing.Optional[typing.List[Activity]] = None
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
