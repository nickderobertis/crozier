

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DupeSearchEvidence(UniversalBaseModel):
    candidate_count: typing_extensions.Annotated[
        int, FieldMetadata(alias="candidateCount"), pydantic.Field(alias="candidateCount")
    ]
    complete: bool
    pages: int
    scope: typing.Optional[str] = None
    warnings: typing.Optional[typing.List[str]] = None
    work_scope: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="workScope"), pydantic.Field(alias="workScope")
    ] = None
    wrong_work_count: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="wrongWorkCount"), pydantic.Field(alias="wrongWorkCount")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
