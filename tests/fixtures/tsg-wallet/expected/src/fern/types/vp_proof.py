

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .data_integrity_proof import DataIntegrityProof


class VpProof(UniversalBaseModel):
    context: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="@context"), pydantic.Field(alias="@context")
    ]
    type: typing.List[str]
    holder: str
    proof: DataIntegrityProof

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
