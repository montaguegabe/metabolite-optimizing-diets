import pytest
from vmh import vmh


def test_diets():
    diets = vmh.diets()
    assert diets[1]["name"] == "Vegan"
    vegan = diets[1]
    fluxes = vmh.diet_flux(vegan)
    assert len(fluxes) >= 91  # At time of writing is 91, but may grow
