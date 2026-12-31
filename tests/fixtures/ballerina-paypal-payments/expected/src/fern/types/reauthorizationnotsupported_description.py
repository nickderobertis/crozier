

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReauthorizationnotsupportedDescription(enum.StrEnum):
    A_REAUTHORIZE_CANNOT_BE_ATTEMPTED_ON_AN_AUTHORIZATION_ID_THAT_IS_THE_RESULT_OF_A_PRIOR_REAUTHORIZATION_OR_ON_AN_AUTHORIZATION_MADE_ON_AN_ORDER_SAVED_USING_THE_V2ORDERS_ID_SAVE_API = "A reauthorize cannot be attempted on an authorization_id that is the result of a prior reauthorization or on an authorization made on an Order saved using the `v2/orders/id/save` API."

    def visit(
        self,
        a_reauthorize_cannot_be_attempted_on_an_authorization_id_that_is_the_result_of_a_prior_reauthorization_or_on_an_authorization_made_on_an_order_saved_using_the_v2orders_id_save_api: typing.Callable[
            [], T_Result
        ],
    ) -> T_Result:
        if (
            self
            is ReauthorizationnotsupportedDescription.A_REAUTHORIZE_CANNOT_BE_ATTEMPTED_ON_AN_AUTHORIZATION_ID_THAT_IS_THE_RESULT_OF_A_PRIOR_REAUTHORIZATION_OR_ON_AN_AUTHORIZATION_MADE_ON_AN_ORDER_SAVED_USING_THE_V2ORDERS_ID_SAVE_API
        ):
            return a_reauthorize_cannot_be_attempted_on_an_authorization_id_that_is_the_result_of_a_prior_reauthorization_or_on_an_authorization_made_on_an_order_saved_using_the_v2orders_id_save_api()
