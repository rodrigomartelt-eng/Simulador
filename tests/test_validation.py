import numpy as np
import pytest

from src.factory.propagation_factory import PropagationFactory
from src.models.base_model import BasePropagationModel
from src.models.free_space import FreeSpaceModel
from src.simulations.shannon_service import ShannonService
from src.simulations.snr_service import SNRService


class _DummyModel(BasePropagationModel):
	def calculate_path_loss(self, frequency_mhz, distance_km, **kwargs):
		self._validate_positive(frequency_mhz, "frequency_mhz")
		self._validate_positive(distance_km, "distance_km")
		return np.asarray(frequency_mhz, dtype=float) + np.asarray(distance_km, dtype=float)


@pytest.mark.unit
def test_negative_frequency_raises():
	model = FreeSpaceModel()
	with pytest.raises(ValueError) as exc:
		model.calculate_path_loss(-900.0, 1.0)
	assert "frequency_mhz must be positive" in str(exc.value)


@pytest.mark.unit
def test_negative_distance_raises():
	model = FreeSpaceModel()
	with pytest.raises(ValueError) as exc:
		model.calculate_path_loss(900.0, -1.0)
	assert "distance_km must be positive" in str(exc.value)


@pytest.mark.unit
def test_invalid_bandwidth_raises():
	with pytest.raises(ValueError) as exc:
		SNRService.noise_power_dbm(-174.0, 0.0)
	assert "bandwidth_hz must be positive" in str(exc.value)
	with pytest.raises(ValueError) as exc2:
		ShannonService.calculate_capacity_bps(-1.0, 10.0)
	assert "bandwidth_hz must be positive" in str(exc2.value)


@pytest.mark.unit
def test_invalid_string_input_raises():
	model = FreeSpaceModel()
	with pytest.raises(ValueError):
		model.calculate_path_loss("abc", 1.0)


@pytest.mark.unit
def test_factory_empty_name_raises():
	factory = PropagationFactory()
	with pytest.raises(ValueError) as exc:
		factory.create("")
	assert "model_name is required" in str(exc.value)


@pytest.mark.unit
def test_base_model_validate_positive_array():
	model = _DummyModel()
	with pytest.raises(ValueError) as exc:
		model.calculate_path_loss([1.0, -2.0], [1.0, 2.0])
	assert "frequency_mhz must be positive" in str(exc.value)
