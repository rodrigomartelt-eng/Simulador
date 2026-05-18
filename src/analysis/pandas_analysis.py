from __future__ import annotations

from typing import Dict, Any, List

import pandas as pd

from src.simulations.simulation_service import SimulationService, SimulationParams


class PandasAnalysis:
	"""Batch simulation analysis helpers using Pandas."""
	def run_batch(
		self,
		params_list: List[SimulationParams],
		simulation_service: SimulationService,
	) -> pd.DataFrame:
		"""Run simulations in batch and return a DataFrame.

		Args:
			params_list: List of simulation parameter objects.
			simulation_service: Simulation service instance.

		Returns:
			DataFrame with simulation results.
		"""
		records: List[Dict[str, Any]] = []
		for params in params_list:
			records.append(simulation_service.run(params))
		return pd.DataFrame.from_records(records)

	def statistics(self, df: pd.DataFrame) -> pd.DataFrame:
		"""Return descriptive statistics for numeric columns.

		Args:
			df: DataFrame with simulation results.

		Returns:
			DataFrame with descriptive statistics.
		"""
		numeric_cols = df.select_dtypes(include=["number"]).columns
		return df[numeric_cols].describe().T

	def export_csv(self, df: pd.DataFrame, output_path: str) -> None:
		"""Export results to CSV.

		Args:
			df: DataFrame to export.
			output_path: Destination CSV path.
		"""
		df.to_csv(output_path, index=False)
