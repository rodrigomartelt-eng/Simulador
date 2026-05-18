from __future__ import annotations

import numpy as np


class ShannonService:
	"""Service for Shannon capacity calculation."""
	@staticmethod
	def calculate_capacity_bps(bandwidth_hz: float, snr_db: float) -> float:
		"""Compute Shannon capacity in bps.

		Args:
			bandwidth_hz: Channel bandwidth in Hz.
			snr_db: Signal-to-noise ratio in dB.

		Returns:
			Capacity in bps.
		"""
		if bandwidth_hz <= 0:
			raise ValueError("bandwidth_hz must be positive")
		snr_linear = 10.0 ** (snr_db / 10.0)
		return float(bandwidth_hz * np.log2(1.0 + snr_linear))
