import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_get_all_menu(client: AsyncClient):
    """Test getting all menu items"""
    response = await client.get("/menu")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

@pytest.mark.asyncio
async def test_get_menu_by_category(client: AsyncClient):
    """Test filtering menu by category"""
    response = await client.get("/menu/pizzas")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    # All items should be pizzas
    for item in data:
        assert item["category"] == "pizzas"

@pytest.mark.asyncio
async def test_get_menu_invalid_category(client: AsyncClient):
    """Test getting menu with non-existent category returns empty list"""
    response = await client.get("/menu/invalid_category")
    assert response.status_code == 200
    data = response.json()
    assert data == []