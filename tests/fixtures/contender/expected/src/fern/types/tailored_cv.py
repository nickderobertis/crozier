

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tailored_section import TailoredSection


class TailoredCv(UniversalBaseModel):
    job_spec_ref: typing_extensions.Annotated[
        str, FieldMetadata(alias="jobSpecRef"), pydantic.Field(alias="jobSpecRef")
    ]
    master_version: typing_extensions.Annotated[
        str, FieldMetadata(alias="masterVersion"), pydantic.Field(alias="masterVersion")
    ]
    parent_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="parentVersion"), pydantic.Field(alias="parentVersion")
    ] = None
    sections: typing.Optional[typing.List[TailoredSection]] = None
    summary: str
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
