from __future__ import annotations

import numpy as np

from .base_model import BasePropagationModel, NumberOrArray


class FreeSpaceModel(BasePropagationModel):
	"""Free-space path loss model."""
	name = "free_space"

	def calculate_path_loss(
		self,
		frequency_mhz: NumberOrArray,
		distance_km: NumberOrArray,
		**kwargs: float,
	) -> np.ndarray:
		"""Calculate free-space path loss.

		Args:
			frequency_mhz: Carrier frequency in MHz.
			distance_km: Link distance in km.
			**kwargs: Unused extra parameters.

		Returns:
			Path loss in dB as a NumPy array.
		"""
		self._validate_positive(frequency_mhz, "frequency_mhz")
		self._validate_positive(distance_km, "distance_km")

		f = np.asarray(frequency_mhz, dtype=float)
		d = np.asarray(distance_km, dtype=float)
		return 32.45 + 20.0 * np.log10(d) + 20.0 * np.log10(f)
