

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .result_display_line import ResultDisplayLine


class ResultDisplayMetadata(UniversalBaseModel):
    metalines: typing.Optional[typing.List[ResultDisplayLine]] = pydantic.Field(default=None)
    """
    The metalines content to be displayed with the result.
    """

    object_type_label: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="objectTypeLabel"),
        pydantic.Field(alias="objectTypeLabel", description="The display label for the object."),
    ] = None
    """
    The display label for the object.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(ResultDisplayMetadata)
