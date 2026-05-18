import sqlite3

import pytest

from src.database.repository import SimulationRepository


@pytest.mark.integration
def test_database_save_and_get(temp_database, sample_simulation_data):
	repo = SimulationRepository()
	sim_id = repo.save_simulation(sample_simulation_data)
	assert sim_id > 0

	loaded = repo.get_simulation_by_id(sim_id)
	assert loaded is not None
	assert loaded["model"] == sample_simulation_data["model"]
	assert loaded["frequency_mhz"] == sample_simulation_data["frequency_mhz"]


@pytest.mark.integration
def test_database_get_all(temp_database, sample_simulation_data):
	repo = SimulationRepository()
	repo.save_simulation(sample_simulation_data)
	repo.save_simulation(sample_simulation_data)

	rows = repo.get_all_simulations()
	assert len(rows) == 2
	assert rows[0]["id"] > rows[1]["id"]


@pytest.mark.integration
def test_initialize_db_creates_table(temp_database):
	with sqlite3.connect(str(temp_database)) as conn:
		rows = conn.execute(
			"SELECT name FROM sqlite_master WHERE type='table' AND name='simulations';"
		).fetchall()
	assert len(rows) == 1
