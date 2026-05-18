from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Union

import numpy as np


NumberOrArray = Union[float, np.ndarray]


class BasePropagationModel(ABC):
	"""Abstract base class for propagation models."""
	name: str = "base"

	def _validate_positive(self, value: NumberOrArray, label: str) -> None:
		"""Validate that a value is strictly positive.

		Args:
			value: Numeric value or array to validate.
			label: Field name for error messages.

		Raises:
			ValueError: If any value is less than or equal to zero.
		"""
		arr = np.asarray(value, dtype=float)
		if np.any(arr <= 0):
			raise ValueError(f"{label} must be positive")

	@abstractmethod
	def calculate_path_loss(
		self,
		frequency_mhz: NumberOrArray,
		distance_km: NumberOrArray,
		**kwargs: float,
	) -> np.ndarray:
		"""Calculate path loss in dB.

		Args:
			frequency_mhz: Carrier frequency in MHz.
			distance_km: Link distance in km.
			**kwargs: Model-specific parameters.

		Returns:
			Path loss in dB as a NumPy array.
		"""
		raise NotImplementedError
