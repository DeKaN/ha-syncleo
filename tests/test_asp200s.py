from types import SimpleNamespace

import pytest
from homeassistant.components.climate import ClimateEntityFeature

from custom_components.syncleo.climate import SyncleoClimate
from custom_components.syncleo.utils import get_device_profile


@pytest.mark.parametrize(
    ("kind", "installed", "reported", "expected"),
    [
        (59, False, True, True),
        (59, False, False, False),
        (59, True, False, True),
        (30, False, True, False),
    ],
)
def test_setpoint_capability(kind, installed, reported, expected):
    entity = SimpleNamespace(
        _profile=get_device_profile("rusclimate", kind),
        _reported_setpoint=reported,
        _requirement_is_absent=lambda _: not installed,
    )
    features = SyncleoClimate.supported_features.fget(entity)
    assert bool(features & ClimateEntityFeature.TARGET_TEMPERATURE) == expected
