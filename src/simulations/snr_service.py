from __future__ import annotations

import numpy as np


class SNRService:
	"""Service for SNR and noise power calculations."""
	@staticmethod
	def noise_power_dbm(noise_density_dbm_hz: float, bandwidth_hz: float) -> float:
		"""Compute noise power in dBm.

		Args:
			noise_density_dbm_hz: Noise density in dBm/Hz.
			bandwidth_hz: Bandwidth in Hz.

		Returns:
			Noise power in dBm.
		"""
		if bandwidth_hz <= 0:
			raise ValueError("bandwidth_hz must be positive")
		return float(noise_density_dbm_hz + 10.0 * np.log10(bandwidth_hz))

	@staticmethod
	def calculate_snr_db(
		tx_power_dbm: float, path_loss_db: float, noise_power_dbm: float
	) -> float:
		"""Compute SNR in dB.

		Args:
			tx_power_dbm: Transmit power in dBm.
			path_loss_db: Path loss in dB.
			noise_power_dbm: Noise power in dBm.

		Returns:
			SNR in dB.
		"""
		return float(tx_power_dbm - path_loss_db - noise_power_dbm)
