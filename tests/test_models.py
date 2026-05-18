import pytest

from src.models.cost231 import Cost231Model
from src.models.free_space import FreeSpaceModel
from src.models.okumura import OkumuraModel


@pytest.mark.unit
def test_free_space_path_loss_increases_with_distance():
	model = FreeSpaceModel()
	loss_1km = float(model.calculate_path_loss(900.0, 1.0))
	loss_2km = float(model.calculate_path_loss(900.0, 2.0))
	assert loss_1km > 0
	assert loss_2km > loss_1km


@pytest.mark.unit
def test_free_space_known_value():
	model = FreeSpaceModel()
	loss = float(model.calculate_path_loss(900.0, 1.0))
	assert loss == pytest.approx(91.53, abs=0.1)


@pytest.mark.unit
def test_okumura_environments_ordering():
	model = OkumuraModel()
	urban = float(model.calculate_path_loss(900.0, 2.0, environment="urban"))
	suburban = float(model.calculate_path_loss(900.0, 2.0, environment="suburban"))
	rural = float(model.calculate_path_loss(900.0, 2.0, environment="rural"))
	assert urban > suburban
	assert suburban > rural


@pytest.mark.unit
def test_cost231_environment_constant():
	model = Cost231Model()
	urban = float(model.calculate_path_loss(1800.0, 2.0, environment="urban"))
	suburban = float(model.calculate_path_loss(1800.0, 2.0, environment="suburban"))
	assert urban > suburban


@pytest.mark.unit
def test_cost231_frequency_positive():
	model = Cost231Model()
	loss_low = float(model.calculate_path_loss(900.0, 2.0))
	loss_high = float(model.calculate_path_loss(1800.0, 2.0))
	assert loss_high > loss_low
