import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_get_active_orders_empty(client: AsyncClient):
    """Test getting active orders when none exist"""
    response = await client.get("/orders/orders/active")
    # Can be 404 if no orders or 200 with empty list
    assert response.status_code in [200, 404]

@pytest.mark.asyncio
async def test_create_order_invalid_table(client: AsyncClient):
    """Test creating order with invalid table number"""
    response = await client.post("/orders/create_order", json={
        "table_number": 99,  # Invalid - only 1-40
        "kellner_id": 1
    })
    assert response.status_code == 400
    assert "Table number" in response.json()["detail"]

@pytest.mark.asyncio
async def test_add_item_to_nonexistent_order(client: AsyncClient):
    """Test adding item to non-existent order"""
    response = await client.post("/orders/orders/9999/items", json={
        "menu_item_id": 1,
        "quantity": 2
    })
    assert response.status_code == 404
    assert "Order not found" in response.json()["detail"]