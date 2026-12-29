

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TurnCompleteReason(enum.StrEnum):
    """
    The reason why the turn is complete.
    """

    TURN_COMPLETE_REASON_UNSPECIFIED = "TURN_COMPLETE_REASON_UNSPECIFIED"
    MALFORMED_FUNCTION_CALL = "MALFORMED_FUNCTION_CALL"
    RESPONSE_REJECTED = "RESPONSE_REJECTED"
    NEED_MORE_INPUT = "NEED_MORE_INPUT"
    PROHIBITED_INPUT_CONTENT = "PROHIBITED_INPUT_CONTENT"
    IMAGE_PROHIBITED_INPUT_CONTENT = "IMAGE_PROHIBITED_INPUT_CONTENT"
    INPUT_TEXT_CONTAIN_PROMINENT_PERSON_PROHIBITED = "INPUT_TEXT_CONTAIN_PROMINENT_PERSON_PROHIBITED"
    INPUT_IMAGE_CELEBRITY = "INPUT_IMAGE_CELEBRITY"
    INPUT_IMAGE_PHOTO_REALISTIC_CHILD_PROHIBITED = "INPUT_IMAGE_PHOTO_REALISTIC_CHILD_PROHIBITED"
    INPUT_TEXT_NCII_PROHIBITED = "INPUT_TEXT_NCII_PROHIBITED"
    INPUT_OTHER = "INPUT_OTHER"
    INPUT_IP_PROHIBITED = "INPUT_IP_PROHIBITED"
    BLOCKLIST = "BLOCKLIST"
    UNSAFE_PROMPT_FOR_IMAGE_GENERATION = "UNSAFE_PROMPT_FOR_IMAGE_GENERATION"
    GENERATED_IMAGE_SAFETY = "GENERATED_IMAGE_SAFETY"
    GENERATED_CONTENT_SAFETY = "GENERATED_CONTENT_SAFETY"
    GENERATED_AUDIO_SAFETY = "GENERATED_AUDIO_SAFETY"
    GENERATED_VIDEO_SAFETY = "GENERATED_VIDEO_SAFETY"
    GENERATED_CONTENT_PROHIBITED = "GENERATED_CONTENT_PROHIBITED"
    GENERATED_CONTENT_BLOCKLIST = "GENERATED_CONTENT_BLOCKLIST"
    GENERATED_IMAGE_PROHIBITED = "GENERATED_IMAGE_PROHIBITED"
    GENERATED_IMAGE_CELEBRITY = "GENERATED_IMAGE_CELEBRITY"
    GENERATED_IMAGE_PROMINENT_PEOPLE_DETECTED_BY_REWRITER = "GENERATED_IMAGE_PROMINENT_PEOPLE_DETECTED_BY_REWRITER"
    GENERATED_IMAGE_IDENTIFIABLE_PEOPLE = "GENERATED_IMAGE_IDENTIFIABLE_PEOPLE"
    GENERATED_IMAGE_MINORS = "GENERATED_IMAGE_MINORS"
    OUTPUT_IMAGE_IP_PROHIBITED = "OUTPUT_IMAGE_IP_PROHIBITED"
    GENERATED_OTHER = "GENERATED_OTHER"
    MAX_REGENERATION_REACHED = "MAX_REGENERATION_REACHED"

    def visit(
        self,
        turn_complete_reason_unspecified: typing.Callable[[], T_Result],
        malformed_function_call: typing.Callable[[], T_Result],
        response_rejected: typing.Callable[[], T_Result],
        need_more_input: typing.Callable[[], T_Result],
        prohibited_input_content: typing.Callable[[], T_Result],
        image_prohibited_input_content: typing.Callable[[], T_Result],
        input_text_contain_prominent_person_prohibited: typing.Callable[[], T_Result],
        input_image_celebrity: typing.Callable[[], T_Result],
        input_image_photo_realistic_child_prohibited: typing.Callable[[], T_Result],
        input_text_ncii_prohibited: typing.Callable[[], T_Result],
        input_other: typing.Callable[[], T_Result],
        input_ip_prohibited: typing.Callable[[], T_Result],
        blocklist: typing.Callable[[], T_Result],
        unsafe_prompt_for_image_generation: typing.Callable[[], T_Result],
        generated_image_safety: typing.Callable[[], T_Result],
        generated_content_safety: typing.Callable[[], T_Result],
        generated_audio_safety: typing.Callable[[], T_Result],
        generated_video_safety: typing.Callable[[], T_Result],
        generated_content_prohibited: typing.Callable[[], T_Result],
        generated_content_blocklist: typing.Callable[[], T_Result],
        generated_image_prohibited: typing.Callable[[], T_Result],
        generated_image_celebrity: typing.Callable[[], T_Result],
        generated_image_prominent_people_detected_by_rewriter: typing.Callable[[], T_Result],
        generated_image_identifiable_people: typing.Callable[[], T_Result],
        generated_image_minors: typing.Callable[[], T_Result],
        output_image_ip_prohibited: typing.Callable[[], T_Result],
        generated_other: typing.Callable[[], T_Result],
        max_regeneration_reached: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TurnCompleteReason.TURN_COMPLETE_REASON_UNSPECIFIED:
            return turn_complete_reason_unspecified()
        if self is TurnCompleteReason.MALFORMED_FUNCTION_CALL:
            return malformed_function_call()
        if self is TurnCompleteReason.RESPONSE_REJECTED:
            return response_rejected()
        if self is TurnCompleteReason.NEED_MORE_INPUT:
            return need_more_input()
        if self is TurnCompleteReason.PROHIBITED_INPUT_CONTENT:
            return prohibited_input_content()
        if self is TurnCompleteReason.IMAGE_PROHIBITED_INPUT_CONTENT:
            return image_prohibited_input_content()
        if self is TurnCompleteReason.INPUT_TEXT_CONTAIN_PROMINENT_PERSON_PROHIBITED:
            return input_text_contain_prominent_person_prohibited()
        if self is TurnCompleteReason.INPUT_IMAGE_CELEBRITY:
            return input_image_celebrity()
        if self is TurnCompleteReason.INPUT_IMAGE_PHOTO_REALISTIC_CHILD_PROHIBITED:
            return input_image_photo_realistic_child_prohibited()
        if self is TurnCompleteReason.INPUT_TEXT_NCII_PROHIBITED:
            return input_text_ncii_prohibited()
        if self is TurnCompleteReason.INPUT_OTHER:
            return input_other()
        if self is TurnCompleteReason.INPUT_IP_PROHIBITED:
            return input_ip_prohibited()
        if self is TurnCompleteReason.BLOCKLIST:
            return blocklist()
        if self is TurnCompleteReason.UNSAFE_PROMPT_FOR_IMAGE_GENERATION:
            return unsafe_prompt_for_image_generation()
        if self is TurnCompleteReason.GENERATED_IMAGE_SAFETY:
            return generated_image_safety()
        if self is TurnCompleteReason.GENERATED_CONTENT_SAFETY:
            return generated_content_safety()
        if self is TurnCompleteReason.GENERATED_AUDIO_SAFETY:
            return generated_audio_safety()
        if self is TurnCompleteReason.GENERATED_VIDEO_SAFETY:
            return generated_video_safety()
        if self is TurnCompleteReason.GENERATED_CONTENT_PROHIBITED:
            return generated_content_prohibited()
        if self is TurnCompleteReason.GENERATED_CONTENT_BLOCKLIST:
            return generated_content_blocklist()
        if self is TurnCompleteReason.GENERATED_IMAGE_PROHIBITED:
            return generated_image_prohibited()
        if self is TurnCompleteReason.GENERATED_IMAGE_CELEBRITY:
            return generated_image_celebrity()
        if self is TurnCompleteReason.GENERATED_IMAGE_PROMINENT_PEOPLE_DETECTED_BY_REWRITER:
            return generated_image_prominent_people_detected_by_rewriter()
        if self is TurnCompleteReason.GENERATED_IMAGE_IDENTIFIABLE_PEOPLE:
            return generated_image_identifiable_people()
        if self is TurnCompleteReason.GENERATED_IMAGE_MINORS:
            return generated_image_minors()
        if self is TurnCompleteReason.OUTPUT_IMAGE_IP_PROHIBITED:
            return output_image_ip_prohibited()
        if self is TurnCompleteReason.GENERATED_OTHER:
            return generated_other()
        if self is TurnCompleteReason.MAX_REGENERATION_REACHED:
            return max_regeneration_reached()
