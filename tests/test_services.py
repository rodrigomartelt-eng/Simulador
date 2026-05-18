import pytest

from src.models.free_space import FreeSpaceModel
from src.simulations.ber_service import BERService
from src.simulations.shannon_service import ShannonService
from src.simulations.simulation_service import SimulationParams, SimulationService
from src.simulations.snr_service import SNRService


@pytest.mark.unit
def test_noise_power_dbm():
	noise = SNRService.noise_power_dbm(-174.0, 10_000_000.0)
	assert noise == pytest.approx(-104.0, abs=0.5)


@pytest.mark.unit
def test_snr_db_formula():
	snr = SNRService.calculate_snr_db(43.0, 97.5, -104.0)
	assert snr == pytest.approx(49.5, abs=0.5)


@pytest.mark.unit
def test_shannon_capacity():
	capacity = ShannonService.calculate_capacity_bps(1_000_000.0, 0.0)
	assert capacity == pytest.approx(1_000_000.0, rel=1e-3)


@pytest.mark.unit
def test_ber_decreases_with_snr():
	ber_low = BERService.calculate_ber(0.0)
	ber_high = BERService.calculate_ber(10.0)
	assert 0.0 <= ber_low <= 1.0
	assert 0.0 <= ber_high <= 1.0
	assert ber_high < ber_low


@pytest.mark.integration
def test_simulation_service_flow():
	model = FreeSpaceModel()
	service = SimulationService(model)
	params = SimulationParams(
		model_name="free_space",
		frequency_mhz=900.0,
		distance_km=2.0,
		tx_power_dbm=43.0,
		noise_density_dbm_hz=-174.0,
		bandwidth_hz=10_000_000.0,
		environment="urban",
		hb_m=50.0,
		hm_m=1.5,
	)
	result = service.run(params)
	assert result["path_loss_db"] > 0
	assert result["capacity_bps"] > 0
	assert result["snr_db"] < 100
