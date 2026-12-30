

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .repository_webref_triple_annotation import RepositoryWebrefTripleAnnotation


class RepositoryWebrefTripleAnnotations(UniversalBaseModel):
    """
    Represents a collection of triples annotated by Webref/Webit. Included in WebrefEntities
    """

    annotations: typing.Optional[typing.List[RepositoryWebrefTripleAnnotation]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(RepositoryWebrefTripleAnnotations)
