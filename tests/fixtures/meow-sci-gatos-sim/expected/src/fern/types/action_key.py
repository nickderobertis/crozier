

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionKey(enum.StrEnum):
    """
    The stable action key the command dispatches on. The same set is reachable on every
    transport. `debug.*` actions require the debug namespace to be enabled.
    """

    VESSEL_IGNITE = "vessel.ignite"
    VESSEL_SHUTDOWN = "vessel.shutdown"
    VESSEL_ENGINE = "vessel.engine"
    VESSEL_STAGE = "vessel.stage"
    VESSEL_THROTTLE = "vessel.throttle"
    VESSEL_LIGHTS = "vessel.lights"
    VESSEL_RCS = "vessel.rcs"
    VESSEL_TRANSLATE = "vessel.translate"
    VESSEL_ATTITUDE_MODE = "vessel.attitude_mode"
    VESSEL_ATTITUDE_FRAME = "vessel.attitude_frame"
    VESSEL_ATTITUDE_TARGET = "vessel.attitude_target"
    VESSEL_BURN = "vessel.burn"
    VESSEL_SCALE = "vessel.scale"
    VESSEL_ALWAYS_RENDER = "vessel.always_render"
    ENGINE_ACTIVE = "engine.active"
    ENGINE_MIN_THROTTLE = "engine.min_throttle"
    RCS_ACTIVE = "rcs.active"
    LIGHT_ON = "light.on"
    LIGHT_BRIGHTNESS = "light.brightness"
    LIGHT_COLOR = "light.color"
    LIGHT_OUTER_ANGLE = "light.outer_angle"
    LIGHT_INNER_ANGLE = "light.inner_angle"
    DECOUPLER_FIRE = "decoupler.fire"
    DOCKING_UNDOCK = "docking.undock"
    CAMERA_FOCUS = "camera.focus"
    ANIMATION_GOAL = "animation.goal"
    AUDIO_PLAY = "audio.play"
    AUDIO_SET = "audio.set"
    AUDIO_STOP = "audio.stop"
    DEBUG_WARP = "debug.warp"
    DEBUG_CONTROL_VESSEL = "debug.control_vessel"
    DEBUG_TELEPORT = "debug.teleport"
    DEBUG_IMPULSE = "debug.impulse"
    DEBUG_REFILL_FUEL = "debug.refill_fuel"
    DEBUG_REFILL_BATTERY = "debug.refill_battery"
    DEBUG_DOCKING_PUSHOFF = "debug.docking_pushoff"
    DEBUG_ALWAYS_RENDER_IVA = "debug.always_render_iva"
    DEBUG_WELD_CREATE = "debug.weld_create"
    DEBUG_WELD_HERE = "debug.weld_here"
    DEBUG_WELD_REMOVE = "debug.weld_remove"
    DEBUG_WELD_ENABLE = "debug.weld_enable"
    DEBUG_WELD_CLEAR = "debug.weld_clear"
    DEBUG_THUG_LIFE_ADD = "debug.thug_life_add"
    DEBUG_THUG_LIFE_REMOVE = "debug.thug_life_remove"
    DEBUG_THUG_LIFE_CLEAR = "debug.thug_life_clear"
    DEBUG_THUG_LIFE_POSITION = "debug.thug_life_position"
    DEBUG_THUG_LIFE_ROTATION = "debug.thug_life_rotation"
    DEBUG_THUG_LIFE_SIZE = "debug.thug_life_size"
    DEBUG_THUG_LIFE_VISIBLE = "debug.thug_life_visible"

    def visit(
        self,
        vessel_ignite: typing.Callable[[], T_Result],
        vessel_shutdown: typing.Callable[[], T_Result],
        vessel_engine: typing.Callable[[], T_Result],
        vessel_stage: typing.Callable[[], T_Result],
        vessel_throttle: typing.Callable[[], T_Result],
        vessel_lights: typing.Callable[[], T_Result],
        vessel_rcs: typing.Callable[[], T_Result],
        vessel_translate: typing.Callable[[], T_Result],
        vessel_attitude_mode: typing.Callable[[], T_Result],
        vessel_attitude_frame: typing.Callable[[], T_Result],
        vessel_attitude_target: typing.Callable[[], T_Result],
        vessel_burn: typing.Callable[[], T_Result],
        vessel_scale: typing.Callable[[], T_Result],
        vessel_always_render: typing.Callable[[], T_Result],
        engine_active: typing.Callable[[], T_Result],
        engine_min_throttle: typing.Callable[[], T_Result],
        rcs_active: typing.Callable[[], T_Result],
        light_on: typing.Callable[[], T_Result],
        light_brightness: typing.Callable[[], T_Result],
        light_color: typing.Callable[[], T_Result],
        light_outer_angle: typing.Callable[[], T_Result],
        light_inner_angle: typing.Callable[[], T_Result],
        decoupler_fire: typing.Callable[[], T_Result],
        docking_undock: typing.Callable[[], T_Result],
        camera_focus: typing.Callable[[], T_Result],
        animation_goal: typing.Callable[[], T_Result],
        audio_play: typing.Callable[[], T_Result],
        audio_set: typing.Callable[[], T_Result],
        audio_stop: typing.Callable[[], T_Result],
        debug_warp: typing.Callable[[], T_Result],
        debug_control_vessel: typing.Callable[[], T_Result],
        debug_teleport: typing.Callable[[], T_Result],
        debug_impulse: typing.Callable[[], T_Result],
        debug_refill_fuel: typing.Callable[[], T_Result],
        debug_refill_battery: typing.Callable[[], T_Result],
        debug_docking_pushoff: typing.Callable[[], T_Result],
        debug_always_render_iva: typing.Callable[[], T_Result],
        debug_weld_create: typing.Callable[[], T_Result],
        debug_weld_here: typing.Callable[[], T_Result],
        debug_weld_remove: typing.Callable[[], T_Result],
        debug_weld_enable: typing.Callable[[], T_Result],
        debug_weld_clear: typing.Callable[[], T_Result],
        debug_thug_life_add: typing.Callable[[], T_Result],
        debug_thug_life_remove: typing.Callable[[], T_Result],
        debug_thug_life_clear: typing.Callable[[], T_Result],
        debug_thug_life_position: typing.Callable[[], T_Result],
        debug_thug_life_rotation: typing.Callable[[], T_Result],
        debug_thug_life_size: typing.Callable[[], T_Result],
        debug_thug_life_visible: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionKey.VESSEL_IGNITE:
            return vessel_ignite()
        if self is ActionKey.VESSEL_SHUTDOWN:
            return vessel_shutdown()
        if self is ActionKey.VESSEL_ENGINE:
            return vessel_engine()
        if self is ActionKey.VESSEL_STAGE:
            return vessel_stage()
        if self is ActionKey.VESSEL_THROTTLE:
            return vessel_throttle()
        if self is ActionKey.VESSEL_LIGHTS:
            return vessel_lights()
        if self is ActionKey.VESSEL_RCS:
            return vessel_rcs()
        if self is ActionKey.VESSEL_TRANSLATE:
            return vessel_translate()
        if self is ActionKey.VESSEL_ATTITUDE_MODE:
            return vessel_attitude_mode()
        if self is ActionKey.VESSEL_ATTITUDE_FRAME:
            return vessel_attitude_frame()
        if self is ActionKey.VESSEL_ATTITUDE_TARGET:
            return vessel_attitude_target()
        if self is ActionKey.VESSEL_BURN:
            return vessel_burn()
        if self is ActionKey.VESSEL_SCALE:
            return vessel_scale()
        if self is ActionKey.VESSEL_ALWAYS_RENDER:
            return vessel_always_render()
        if self is ActionKey.ENGINE_ACTIVE:
            return engine_active()
        if self is ActionKey.ENGINE_MIN_THROTTLE:
            return engine_min_throttle()
        if self is ActionKey.RCS_ACTIVE:
            return rcs_active()
        if self is ActionKey.LIGHT_ON:
            return light_on()
        if self is ActionKey.LIGHT_BRIGHTNESS:
            return light_brightness()
        if self is ActionKey.LIGHT_COLOR:
            return light_color()
        if self is ActionKey.LIGHT_OUTER_ANGLE:
            return light_outer_angle()
        if self is ActionKey.LIGHT_INNER_ANGLE:
            return light_inner_angle()
        if self is ActionKey.DECOUPLER_FIRE:
            return decoupler_fire()
        if self is ActionKey.DOCKING_UNDOCK:
            return docking_undock()
        if self is ActionKey.CAMERA_FOCUS:
            return camera_focus()
        if self is ActionKey.ANIMATION_GOAL:
            return animation_goal()
        if self is ActionKey.AUDIO_PLAY:
            return audio_play()
        if self is ActionKey.AUDIO_SET:
            return audio_set()
        if self is ActionKey.AUDIO_STOP:
            return audio_stop()
        if self is ActionKey.DEBUG_WARP:
            return debug_warp()
        if self is ActionKey.DEBUG_CONTROL_VESSEL:
            return debug_control_vessel()
        if self is ActionKey.DEBUG_TELEPORT:
            return debug_teleport()
        if self is ActionKey.DEBUG_IMPULSE:
            return debug_impulse()
        if self is ActionKey.DEBUG_REFILL_FUEL:
            return debug_refill_fuel()
        if self is ActionKey.DEBUG_REFILL_BATTERY:
            return debug_refill_battery()
        if self is ActionKey.DEBUG_DOCKING_PUSHOFF:
            return debug_docking_pushoff()
        if self is ActionKey.DEBUG_ALWAYS_RENDER_IVA:
            return debug_always_render_iva()
        if self is ActionKey.DEBUG_WELD_CREATE:
            return debug_weld_create()
        if self is ActionKey.DEBUG_WELD_HERE:
            return debug_weld_here()
        if self is ActionKey.DEBUG_WELD_REMOVE:
            return debug_weld_remove()
        if self is ActionKey.DEBUG_WELD_ENABLE:
            return debug_weld_enable()
        if self is ActionKey.DEBUG_WELD_CLEAR:
            return debug_weld_clear()
        if self is ActionKey.DEBUG_THUG_LIFE_ADD:
            return debug_thug_life_add()
        if self is ActionKey.DEBUG_THUG_LIFE_REMOVE:
            return debug_thug_life_remove()
        if self is ActionKey.DEBUG_THUG_LIFE_CLEAR:
            return debug_thug_life_clear()
        if self is ActionKey.DEBUG_THUG_LIFE_POSITION:
            return debug_thug_life_position()
        if self is ActionKey.DEBUG_THUG_LIFE_ROTATION:
            return debug_thug_life_rotation()
        if self is ActionKey.DEBUG_THUG_LIFE_SIZE:
            return debug_thug_life_size()
        if self is ActionKey.DEBUG_THUG_LIFE_VISIBLE:
            return debug_thug_life_visible()
