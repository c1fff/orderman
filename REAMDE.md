# Restaurant Management System API

A comprehensive backend system for restaurant management with waiter authentication, menu management, and order tracking.

## 🚀 Features

- **Authentication & Authorization**
  - JWT-based authentication
  - Role-based access control (kellner, oberkellner, admin)
  - Secure PIN-based login for waiters

- **Menu Management**
  - Browse full menu
  - Filter by categories (salads, pizzas, mains, sides, desserts, drinks)
  - Real-time availability tracking

- **Order Management**
  - Create orders for specific tables (1-40)
  - Add/remove items from orders
  - Track order status (new → in_progress → ready → closed)
  - Automatic total amount calculation
  - View active orders across all tables

- **Access Control**
  - Regular waiters: create orders, add items
  - Oberkellner/Admin: delete items, full management access

## 🛠 Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy (async)
- **Validation**: Pydantic
- **Authentication**: JWT (authx)
- **Python**: 3.11+

## 📋 Prerequisites

- Python 3.11 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)

## ⚙️ Installation

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd restaurant-app
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup environment variables**

Create a `.env` file in the root directory:
```env
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/restaurant_db
DATABASE_URL_asyncpg=postgresql+asyncpg://postgres:your_password@localhost:5432/restaurant_db
SECRET_KEY=your-secret-key-min-32-chars
DEBUG=True
```

5. **Initialize database**

Run the SQL scripts to create tables and populate initial data:
- Create kellners (waiters)
- Populate menu with items

Or use the API endpoint:
```bash
POST /db/setup_db
```

6. **Run the application**
```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

Once the server is running, access the interactive API documentation:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔑 API Endpoints Overview

### Authentication
- `POST /auth/login` - Login with PIN
- `POST /auth/create` - Create new waiter (admin only)
- `GET /auth/get_me` - Get current user info

### Menu
- `GET /menu` - Get all menu items
- `GET /menu/{category}` - Get items by category

### Orders
- `POST /orders/create_order` - Create new order (authenticated)
- `GET /orders/order/table/{table_number}` - Get order for specific table
- `GET /orders/orders/active` - Get all active orders
- `POST /orders/orders/{order_id}/items` - Add item to order (authenticated)
- `DELETE /orders/orders/items/{item_id}` - Delete item (oberkellner only)
- `PATCH /orders/orders/{order_id}/status` - Update order status

## 👥 User Roles

- **kellner** (Waiter): Can create orders, add items
- **oberkellner** (Head Waiter): All waiter permissions + delete items
- **admin**: Full system access

## 🗂 Project Structure
```
restaurant-app/
├── src/
│   ├── auth/          # Authentication & authorization
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── services.py
│   │   ├── repository.py
│   │   ├── views.py
│   │   └── dependencies.py
│   ├── menu/          # Menu management
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── services.py
│   │   ├── repository.py
│   │   └── views.py
│   ├── orders/        # Order management
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── services.py
│   │   ├── repository.py
│   │   └── views.py
│   ├── db/            # Database configuration
│   │   ├── base.py
│   │   └── session.py
│   └── config.py      # App configuration
├── main.py            # Application entry point
├── requirements.txt
├── .env.example
└── README.md
```

## 🧪 Testing

Run tests with pytest:
```bash
pytest tests/ -v
```

## 📝 Example Usage

### 1. Login as waiter
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"pin": "1234"}'
```

### 2. Create order for table 5
```bash
curl -X POST "http://localhost:8000/orders/create_order" \
  -H "Content-Type: application/json" \
  -d '{"table_number": 5, "kellner_id": 1}'
```

### 3. Add pizza to order
```bash
curl -X POST "http://localhost:8000/orders/orders/1/items" \
  -H "Content-Type: application/json" \
  -d '{"menu_item_id": 15, "quantity": 2}'
```

### 4. View active orders
```bash
curl -X GET "http://localhost:8000/orders/orders/active"
```

## 🔒 Security Notes

- Never commit `.env` file
- Change `SECRET_KEY` in production
- Use strong passwords for PostgreSQL
- Implement rate limiting for production
- Enable HTTPS in production

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is for educational purposes.

## 👨‍💻 Author

Your Name - Restaurant Management System

## 🙏 Acknowledgments

- FastAPI documentation
- SQLAlchemy async patterns
- Restaurant management best practices
