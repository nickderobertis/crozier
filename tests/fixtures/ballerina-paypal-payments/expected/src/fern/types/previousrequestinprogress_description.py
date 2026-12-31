

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreviousrequestinprogressDescription(enum.StrEnum):
    A_PREVIOUS_REQUEST_ON_THIS_RESOURCE_IS_CURRENTLY_IN_PROGRESS_PLEASE_WAIT_FOR_SOMETIME_AND_TRY_AGAIN_IT_IS_BEST_TO_SPACE_OUT_THE_INITIAL_AND_THE_SUBSEQUENT_REQUEST_S_TO_AVOID_RECEIVING_THIS_ERROR = "A previous request on this resource is currently in progress. Please wait for sometime and try again. It is best to space out the initial and the subsequent request(s) to avoid receiving this error."

    def visit(
        self,
        a_previous_request_on_this_resource_is_currently_in_progress_please_wait_for_sometime_and_try_again_it_is_best_to_space_out_the_initial_and_the_subsequent_request_s_to_avoid_receiving_this_error: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is PreviousrequestinprogressDescription.A_PREVIOUS_REQUEST_ON_THIS_RESOURCE_IS_CURRENTLY_IN_PROGRESS_PLEASE_WAIT_FOR_SOMETIME_AND_TRY_AGAIN_IT_IS_BEST_TO_SPACE_OUT_THE_INITIAL_AND_THE_SUBSEQUENT_REQUEST_S_TO_AVOID_RECEIVING_THIS_ERROR
        ):
            return a_previous_request_on_this_resource_is_currently_in_progress_please_wait_for_sometime_and_try_again_it_is_best_to_space_out_the_initial_and_the_subsequent_request_s_to_avoid_receiving_this_error()
