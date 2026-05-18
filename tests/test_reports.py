import os

import pytest

from src.analysis.matplotlib_charts import MatplotlibCharts
from src.reports.pdf_generator import PDFGenerator


@pytest.mark.integration
def test_pdf_generation(tmp_path, sample_dataframe):
	charts = MatplotlibCharts(output_dir=str(tmp_path))
	chart_path = charts.ber_vs_snr(sample_dataframe)

	summary_stats = [
		{"metric": "snr_db", "mean": 10.0, "min": 5.0, "max": 15.0}
	]
	simulations = [
		{
			"id": 1,
			"model": "free_space",
			"frequency_mhz": 900.0,
			"distance_km": 1.0,
			"snr_db": 10.0,
			"ber": 1e-6,
			"capacity_bps": 1e6,
		},
	]

	output_path = tmp_path / "report.pdf"
	PDFGenerator().generate(
		str(output_path),
		"Test Report",
		summary_stats,
		simulations,
		[chart_path],
	)
	assert output_path.exists()
	assert os.path.getsize(output_path) > 0
