

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class FormattedErrorData(UniversalBaseModel):
    formatted_resource: typing_extensions.Annotated[
        typing.Optional["FormattedErrorData"],
        FieldMetadata(alias="formattedResource"),
        pydantic.Field(alias="formattedResource"),
    ] = None
    resource: typing.Optional[str] = None
    resource_dependency: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="resourceDependency"), pydantic.Field(alias="resourceDependency")
    ] = None
    resources: typing.Optional[typing.List[str]] = None
    addresses: typing.Optional[typing.List[str]] = None
    original_error: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalError"), pydantic.Field(alias="originalError")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(FormattedErrorData)
