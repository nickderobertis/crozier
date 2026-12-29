

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_inference_review_named_grant_route_api import RunInferenceReviewNamedGrantRouteApi


class RunInferenceReviewNamedGrant(UniversalBaseModel):
    operator_subjects: typing.List[str]
    worker_image: str
    agent_import_path: str
    recipe_digest: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reviewed Workbench recipe identity
    """

    agent_version: typing.Optional[str] = pydantic.Field(default=None)
    """
    Reviewed native agent preset version
    """

    destination_env: typing.List[str]
    route_api: typing.Optional[RunInferenceReviewNamedGrantRouteApi] = None
    base_url: typing.Optional[str] = None
    allowed_hosts: typing.List[str]
    allowed_models: typing.List[str]
    model_api: typing.Optional[str] = pydantic.Field(default=None)
    """
    Native Harbor agent argument value that selects the wire API style
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
