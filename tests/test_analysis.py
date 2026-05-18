import os

import pandas as pd
import pytest

from src.analysis.matplotlib_charts import MatplotlibCharts
from src.analysis.pandas_analysis import PandasAnalysis
from src.models.free_space import FreeSpaceModel
from src.simulations.simulation_service import SimulationParams, SimulationService


@pytest.mark.integration
def test_batch_simulation_dataframe():
	model = FreeSpaceModel()
	service = SimulationService(model)
	params_list = [
		SimulationParams(
			model_name="free_space",
			frequency_mhz=900.0,
			distance_km=1.0,
			tx_power_dbm=43.0,
			noise_density_dbm_hz=-174.0,
			bandwidth_hz=10_000_000.0,
			environment="urban",
			hb_m=50.0,
			hm_m=1.5,
		),
		SimulationParams(
			model_name="free_space",
			frequency_mhz=900.0,
			distance_km=2.0,
			tx_power_dbm=43.0,
			noise_density_dbm_hz=-174.0,
			bandwidth_hz=10_000_000.0,
			environment="urban",
			hb_m=50.0,
			hm_m=1.5,
		),
	]
	analysis = PandasAnalysis()
	df = analysis.run_batch(params_list, service)
	assert isinstance(df, pd.DataFrame)
	for col in ["path_loss_db", "snr_db", "ber", "capacity_bps"]:
		assert col in df.columns


@pytest.mark.unit
def test_statistics(sample_dataframe):
	analysis = PandasAnalysis()
	stats = analysis.statistics(sample_dataframe)
	assert "mean" in stats.columns
	assert "path_loss_db" in stats.index


@pytest.mark.unit
def test_export_csv(tmp_path, sample_dataframe):
	analysis = PandasAnalysis()
	output_path = tmp_path / "export.csv"
	analysis.export_csv(sample_dataframe, str(output_path))
	assert output_path.exists()
	content = output_path.read_text(encoding="utf-8")
	assert "path_loss_db" in content


@pytest.mark.integration
def test_matplotlib_charts(tmp_path, sample_dataframe):
	charts = MatplotlibCharts(output_dir=str(tmp_path))
	paths = [
		charts.ber_vs_snr(sample_dataframe),
		charts.capacity_vs_distance(sample_dataframe),
		charts.path_loss_vs_distance(sample_dataframe),
	]
	model_dfs = {"free_space": sample_dataframe}
	paths.append(charts.coverage_comparison(model_dfs))
	for path in paths:
		assert os.path.exists(path)
		assert os.path.getsize(path) > 0
