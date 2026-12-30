

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .logical_result_file_capability import LogicalResultFileCapability
from .logical_result_file_cardinality import LogicalResultFileCardinality
from .logical_result_file_confidence_encoding import LogicalResultFileConfidenceEncoding
from .logical_result_file_role import LogicalResultFileRole


class LogicalResultFile(UniversalBaseModel):
    id: str
    name: str
    media_type: str
    size: int
    role: LogicalResultFileRole
    cardinality: LogicalResultFileCardinality
    viewer: str
    preview: typing.Optional[str] = None
    capability: LogicalResultFileCapability
    url: str
    confidence_encoding: typing.Optional[LogicalResultFileConfidenceEncoding] = pydantic.Field(default=None)
    """
    Optional task-declared structure confidence encoding.
    """

    table_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    Bounded table-page URL when the logical file is declared as a table.
    """

    ndarray_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
