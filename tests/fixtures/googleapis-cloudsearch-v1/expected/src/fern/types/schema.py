

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .object_definition import ObjectDefinition


class Schema(UniversalBaseModel):
    """
    The schema definition for a data source.
    """

    object_definitions: typing_extensions.Annotated[
        typing.Optional[typing.List[ObjectDefinition]],
        FieldMetadata(alias="objectDefinitions"),
        pydantic.Field(
            alias="objectDefinitions",
            description="The list of top-level objects for the data source. The maximum number of elements is 10.",
        ),
    ] = None
    """
    The list of top-level objects for the data source. The maximum number of elements is 10.
    """

    operation_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="operationIds"),
        pydantic.Field(
            alias="operationIds",
            description="IDs of the Long Running Operations (LROs) currently running for this schema. After modifying the schema, wait for operations to complete before indexing additional content.",
        ),
    ] = None
    """
    IDs of the Long Running Operations (LROs) currently running for this schema. After modifying the schema, wait for operations to complete before indexing additional content.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Schema)
