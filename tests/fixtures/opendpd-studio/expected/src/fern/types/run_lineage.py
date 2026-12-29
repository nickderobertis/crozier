

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .lineage_link import LineageLink


class RunLineage(UniversalBaseModel):
    """
    The experiment graph around one run: what it used (parents) and what used it (children).
    """

    children: typing.Optional[typing.List[LineageLink]] = None
    parents: typing.Optional[typing.List[LineageLink]] = None
    run_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
