

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .text_configuration_create_request_search_kind import TextConfigurationCreateRequestSearchKind
from .text_configuration_create_request_tsvector import TextConfigurationCreateRequestTsvector


class TextConfigurationCreateRequest(UniversalBaseModel):
    default_limit: typing.Optional[int] = None
    filter_columns: typing.Optional[typing.List[str]] = None
    language: typing.Optional[str] = None
    max_limit: typing.Optional[int] = None
    metadata_columns: typing.Optional[typing.List[str]] = None
    name: str
    row_id_column: typing.Optional[str] = None
    row_id_columns: typing.Optional[typing.List[str]] = None
    schema_name: typing.Optional[str] = None
    search_kind: TextConfigurationCreateRequestSearchKind
    similarity_threshold: typing.Optional[float] = None
    table_name: str
    text_column: typing.Optional[str] = None
    tsvector: typing.Optional[TextConfigurationCreateRequestTsvector] = None
    tsvector_column: typing.Optional[str] = pydantic.Field(default=None)
    """
    Legacy existing-column input. Prefer tsvector.mode=existing.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
