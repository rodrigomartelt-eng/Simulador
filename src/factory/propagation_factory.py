from __future__ import annotations

from typing import Dict, Type

from src.models.base_model import BasePropagationModel
from src.models.cost231 import Cost231Model
from src.models.free_space import FreeSpaceModel
from src.models.okumura import OkumuraModel


class PropagationFactory:
	"""Factory for propagation model instances."""
	_registry: Dict[str, Type[BasePropagationModel]] = {
		"free_space": FreeSpaceModel,
		"freespace": FreeSpaceModel,
		"free": FreeSpaceModel,
		"okumura": OkumuraModel,
		"hata": OkumuraModel,
		"cost231": Cost231Model,
		"cost": Cost231Model,
	}

	def create(self, model_name: str) -> BasePropagationModel:
		"""Create a propagation model by name.

		Args:
			model_name: Model identifier (e.g., "okumura").

		Returns:
			Instance of the requested model.

		Raises:
			ValueError: If the name is empty or not supported.
		"""
		if not model_name:
			raise ValueError("model_name is required")

		key = model_name.strip().lower()
		model_cls = self._registry.get(key)
		if not model_cls:
			valid = ", ".join(sorted(set(self._registry.keys())))
			raise ValueError(f"Unknown model '{model_name}'. Valid: {valid}")

		return model_cls()
