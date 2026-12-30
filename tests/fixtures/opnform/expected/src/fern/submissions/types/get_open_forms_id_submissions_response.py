

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.submission import Submission
from .get_open_forms_id_submissions_response_links import GetOpenFormsIdSubmissionsResponseLinks
from .get_open_forms_id_submissions_response_meta import GetOpenFormsIdSubmissionsResponseMeta


class GetOpenFormsIdSubmissionsResponse(UniversalBaseModel):
    data: typing.Optional[typing.List[Submission]] = None
    links: typing.Optional[GetOpenFormsIdSubmissionsResponseLinks] = None
    meta: typing.Optional[GetOpenFormsIdSubmissionsResponseMeta] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
