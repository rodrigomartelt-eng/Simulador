import pytest

from src.factory.propagation_factory import PropagationFactory
from src.models.cost231 import Cost231Model
from src.models.free_space import FreeSpaceModel
from src.models.okumura import OkumuraModel


@pytest.mark.unit
def test_factory_creates_free_space():
	factory = PropagationFactory()
	model = factory.create("free_space")
	assert isinstance(model, FreeSpaceModel)


@pytest.mark.unit
def test_factory_creates_okumura():
	factory = PropagationFactory()
	model = factory.create("okumura")
	assert isinstance(model, OkumuraModel)


@pytest.mark.unit
def test_factory_creates_cost231():
	factory = PropagationFactory()
	model = factory.create("cost231")
	assert isinstance(model, Cost231Model)


@pytest.mark.unit
def test_factory_invalid_model():
	factory = PropagationFactory()
	with pytest.raises(ValueError) as exc:
		factory.create("invalid")
	assert "Unknown model" in str(exc.value)
