

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .naming_requirement import NamingRequirement
from .naming_status import NamingStatus


class NamingAssessment(UniversalBaseModel):
    missing: typing_extensions.Annotated[
        typing.List[NamingRequirement], FieldMetadata(alias="Missing"), pydantic.Field(alias="Missing")
    ]
    status: typing_extensions.Annotated[NamingStatus, FieldMetadata(alias="Status"), pydantic.Field(alias="Status")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
