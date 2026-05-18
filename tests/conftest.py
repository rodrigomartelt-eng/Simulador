import os
from datetime import UTC, datetime

import matplotlib
import pandas as pd
import pytest

from src.database import db as db_module
from src.models.free_space import FreeSpaceModel


matplotlib.use("Agg")


@pytest.fixture
def sample_simulation_data():
	return {
		"model": "free_space",
		"frequency_mhz": 900.0,
		"distance_km": 2.0,
		"tx_power_dbm": 43.0,
		"noise_density_dbm_hz": -174.0,
		"bandwidth_hz": 10_000_000.0,
		"environment": "urban",
		"hb_m": 50.0,
		"hm_m": 1.5,
		"path_loss_db": 97.55,
		"snr_db": 49.45,
		"ber": 0.0,
		"capacity_bps": 1.64e8,
		"created_at": datetime.now(UTC).isoformat(timespec="seconds"),
	}


@pytest.fixture
def temp_database(tmp_path, monkeypatch):
	db_path = tmp_path / "simulations.db"
	monkeypatch.setattr(db_module, "get_db_path", lambda: str(db_path))
	db_module.initialize_db()
	return db_path


@pytest.fixture
def sample_dataframe():
	return pd.DataFrame(
		[
			{
				"id": 1,
				"model": "free_space",
				"frequency_mhz": 900.0,
				"distance_km": 1.0,
				"tx_power_dbm": 43.0,
				"noise_density_dbm_hz": -174.0,
				"bandwidth_hz": 10_000_000.0,
				"environment": "urban",
				"hb_m": 50.0,
				"hm_m": 1.5,
				"path_loss_db": 91.53,
				"snr_db": 55.47,
				"ber": 1e-8,
				"capacity_bps": 1.84e8,
				"created_at": "2026-01-01T00:00:00",
			},
			{
				"id": 2,
				"model": "free_space",
				"frequency_mhz": 900.0,
				"distance_km": 2.0,
				"tx_power_dbm": 43.0,
				"noise_density_dbm_hz": -174.0,
				"bandwidth_hz": 10_000_000.0,
				"environment": "urban",
				"hb_m": 50.0,
				"hm_m": 1.5,
				"path_loss_db": 97.55,
				"snr_db": 49.45,
				"ber": 1e-6,
				"capacity_bps": 1.64e8,
				"created_at": "2026-01-01T00:00:00",
			},
		]
	)


@pytest.fixture
def sample_model():
	return FreeSpaceModel()
