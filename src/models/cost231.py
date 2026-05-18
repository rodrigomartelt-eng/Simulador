from __future__ import annotations

import numpy as np

from .base_model import BasePropagationModel, NumberOrArray


class Cost231Model(BasePropagationModel):
	"""COST-231 propagation model."""
	name = "cost231"

	def calculate_path_loss(
		self,
		frequency_mhz: NumberOrArray,
		distance_km: NumberOrArray,
		hb_m: float = 50.0,
		hm_m: float = 1.5,
		environment: str = "urban",
		**kwargs: float,
	) -> np.ndarray:
		"""Calculate COST-231 path loss.

		Args:
			frequency_mhz: Carrier frequency in MHz.
			distance_km: Link distance in km.
			hb_m: Base station antenna height in meters.
			hm_m: Mobile antenna height in meters.
			environment: urban or suburban.
			**kwargs: Unused extra parameters.

		Returns:
			Path loss in dB as a NumPy array.
		"""
		self._validate_positive(frequency_mhz, "frequency_mhz")
		self._validate_positive(distance_km, "distance_km")
		self._validate_positive(hb_m, "hb_m")
		self._validate_positive(hm_m, "hm_m")

		f = np.asarray(frequency_mhz, dtype=float)
		d = np.asarray(distance_km, dtype=float)
		log_f = np.log10(f)

		a_hm = (1.1 * log_f - 0.7) * hm_m - (1.56 * log_f - 0.8)

		env = (environment or "urban").strip().lower()
		c = 3.0 if env in {"urban", "metropolitan", "metro", "city"} else 0.0

		return (
			46.3
			+ 33.9 * log_f
			- 13.82 * np.log10(hb_m)
			- a_hm
			+ (44.9 - 6.55 * np.log10(hb_m)) * np.log10(d)
			+ c
		)
