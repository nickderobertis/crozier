

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1AtsCandidatesRequestSource(enum.StrEnum):
    INDEED = "indeed"
    LINKEDIN = "linkedin"
    JOB_TARGET = "JobTarget"
    MANUALLY_ADDED = "manually_added"
    ORGANIC = "organic"
    JOBPOSTING = "jobposting"
    JOIN = "JOIN"

    def visit(
        self,
        indeed: typing.Callable[[], T_Result],
        linkedin: typing.Callable[[], T_Result],
        job_target: typing.Callable[[], T_Result],
        manually_added: typing.Callable[[], T_Result],
        organic: typing.Callable[[], T_Result],
        jobposting: typing.Callable[[], T_Result],
        join: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV1AtsCandidatesRequestSource.INDEED:
            return indeed()
        if self is PostV1AtsCandidatesRequestSource.LINKEDIN:
            return linkedin()
        if self is PostV1AtsCandidatesRequestSource.JOB_TARGET:
            return job_target()
        if self is PostV1AtsCandidatesRequestSource.MANUALLY_ADDED:
            return manually_added()
        if self is PostV1AtsCandidatesRequestSource.ORGANIC:
            return organic()
        if self is PostV1AtsCandidatesRequestSource.JOBPOSTING:
            return jobposting()
        if self is PostV1AtsCandidatesRequestSource.JOIN:
            return join()
