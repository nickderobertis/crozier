

from __future__ import annotations

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .retriever_pipeline import RetrieverPipeline


class Retriever(UniversalBaseModel):
    """
    An entity that retrieves context nodes from several sub RetrieverTools.
    """

    name: str = pydantic.Field()
    """
    A name for the retriever tool. Will default to the pipeline name if not provided.
    """

    pipelines: typing.Optional[typing.List[RetrieverPipeline]] = pydantic.Field(default=None)
    """
    The pipelines this retriever uses.
    """

    id: str = pydantic.Field()
    """
    Unique identifier
    """

    created_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Creation datetime
    """

    updated_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Update datetime
    """

    project_id: str = pydantic.Field()
    """
    The ID of the project this retriever resides in.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Retriever)
