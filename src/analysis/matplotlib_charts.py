from __future__ import annotations

import os
from typing import Dict, List

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


class MatplotlibCharts:
	"""Chart generator for simulation outputs."""
	def __init__(self, output_dir: str = "diagrams") -> None:
		"""Initialize with an output directory for PNG charts.

		Args:
			output_dir: Directory where charts are saved.
		"""
		self.output_dir = output_dir
		os.makedirs(self.output_dir, exist_ok=True)

	def _save(self, fig: plt.Figure, filename: str) -> str:
		"""Save a figure to disk and return its path.

		Args:
			fig: Matplotlib figure.
			filename: File name for the chart.

		Returns:
			Absolute path to the saved chart.
		"""
		path = os.path.join(self.output_dir, filename)
		fig.savefig(path, dpi=200, bbox_inches="tight")
		plt.close(fig)
		return path

	def ber_vs_snr(self, df: pd.DataFrame) -> str:
		"""Generate BER vs SNR chart.

		Args:
			df: DataFrame with "snr_db" and "ber" columns.

		Returns:
			Path to the saved PNG.
		"""
		fig, ax = plt.subplots()
		ax.plot(df["snr_db"], df["ber"], marker="o", linestyle="-")
		ax.set_title("BER vs SNR")
		ax.set_xlabel("SNR (dB)")
		ax.set_ylabel("BER")
		ax.grid(True, which="both", linestyle="--", linewidth=0.5)
		return self._save(fig, "ber_vs_snr.png")

	def capacity_vs_distance(self, df: pd.DataFrame) -> str:
		"""Generate capacity vs distance chart.

		Args:
			df: DataFrame with "distance_km" and "capacity_bps" columns.

		Returns:
			Path to the saved PNG.
		"""
		fig, ax = plt.subplots()
		ax.plot(df["distance_km"], df["capacity_bps"], marker="o", linestyle="-")
		ax.set_title("Capacity vs Distance")
		ax.set_xlabel("Distance (km)")
		ax.set_ylabel("Capacity (bps)")
		ax.grid(True, linestyle="--", linewidth=0.5)
		return self._save(fig, "capacity_vs_distance.png")

	def path_loss_vs_distance(self, df: pd.DataFrame) -> str:
		"""Generate path loss vs distance chart.

		Args:
			df: DataFrame with "distance_km" and "path_loss_db" columns.

		Returns:
			Path to the saved PNG.
		"""
		fig, ax = plt.subplots()
		ax.plot(df["distance_km"], df["path_loss_db"], marker="o", linestyle="-")
		ax.set_title("Path Loss vs Distance")
		ax.set_xlabel("Distance (km)")
		ax.set_ylabel("Path Loss (dB)")
		ax.grid(True, linestyle="--", linewidth=0.5)
		return self._save(fig, "path_loss_vs_distance.png")

	def coverage_comparison(self, model_dfs: Dict[str, pd.DataFrame]) -> str:
		"""Generate coverage comparison chart for multiple models.

		Args:
			model_dfs: Mapping of model name to DataFrame.

		Returns:
			Path to the saved PNG.
		"""
		fig, ax = plt.subplots()
		for model_name, df in model_dfs.items():
			ax.plot(
				df["distance_km"],
				df["path_loss_db"],
				marker="o",
				linestyle="-",
				label=model_name,
			)
		ax.set_title("Coverage Comparison")
		ax.set_xlabel("Distance (km)")
		ax.set_ylabel("Path Loss (dB)")
		ax.grid(True, linestyle="--", linewidth=0.5)
		ax.legend()
		return self._save(fig, "coverage_comparison.png")