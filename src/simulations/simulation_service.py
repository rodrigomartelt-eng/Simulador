from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Dict, Any

from src.models.base_model import BasePropagationModel
from src.simulations.ber_service import BERService
from src.simulations.shannon_service import ShannonService
from src.simulations.snr_service import SNRService


@dataclass
class SimulationParams:
	"""Input parameters for a link simulation."""
	model_name: str
	frequency_mhz: float
	distance_km: float
	tx_power_dbm: float
	noise_density_dbm_hz: float
	bandwidth_hz: float
	environment: str = "urban"
	hb_m: float = 50.0
	hm_m: float = 1.5


class SimulationService:
	"""Orchestrates a single end-to-end simulation run."""
	def __init__(self, model: BasePropagationModel) -> None:
		"""Initialize with a propagation model instance.

		Args:
			model: Propagation model implementation.
		"""
		self.model = model

	def run(self, params: SimulationParams) -> Dict[str, Any]:
		"""Run a simulation and return computed metrics.

		Args:
			params: Simulation parameters.

		Returns:
			Dictionary with path loss, SNR, BER, capacity, and metadata.
		"""
		path_loss_db = float(
			self.model.calculate_path_loss(
				params.frequency_mhz,
				params.distance_km,
				hb_m=params.hb_m,
				hm_m=params.hm_m,
				environment=params.environment,
			)
		)

		noise_power_dbm = SNRService.noise_power_dbm(
			params.noise_density_dbm_hz, params.bandwidth_hz
		)
		snr_db = SNRService.calculate_snr_db(
			params.tx_power_dbm, path_loss_db, noise_power_dbm
		)
		ber = BERService.calculate_ber(snr_db)
		capacity_bps = ShannonService.calculate_capacity_bps(
			params.bandwidth_hz, snr_db
		)

		return {
			"model": self.model.name,
			"frequency_mhz": params.frequency_mhz,
			"distance_km": params.distance_km,
			"tx_power_dbm": params.tx_power_dbm,
			"noise_density_dbm_hz": params.noise_density_dbm_hz,
			"bandwidth_hz": params.bandwidth_hz,
			"environment": params.environment,
			"hb_m": params.hb_m,
			"hm_m": params.hm_m,
			"path_loss_db": path_loss_db,
			"snr_db": snr_db,
			"ber": ber,
			"capacity_bps": capacity_bps,
			"created_at": datetime.now(UTC).isoformat(timespec="seconds"),
		}
