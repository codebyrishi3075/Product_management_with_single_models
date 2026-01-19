# Product Management System

A Django-based product management application with REST API support. This system allows users to manage, view, and track products with their details through both a web interface and REST API endpoints.

## Features

- **Product Management**: Create, read, update, and delete products
- **Product Database**: Store product information including name, price, and description
- **REST API**: Full-featured REST API for product operations
- **Web Interface**: User-friendly Django template-based interface
- **Real-time Updates**: AJAX-based product listing updates
- **Data Validation**: Input validation and duplicate prevention

## Tech Stack

- **Backend**: Django (Python)
- **Database**: SQLite
- **API**: Django REST Framework
- **Frontend**: HTML, CSS, JavaScript (AJAX)

## Project Structure

```
productManagement/
├── db.sqlite3                 # SQLite database
├── manage.py                  # Django management script
├── productManagement/         # Project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── productMangApp/           # Main application
│   ├── models.py             # Product model
│   ├── views.py              # View handlers
│   ├── urls.py
│   ├── admin.py
│   ├── tests.py
│   └── migrations/           # Database migrations
├── restAPI/                  # REST API application
│   ├── views.py              # API endpoints
│   ├── serializer.py         # DRF serializers
│   ├── urls.py
│   └── apps.py
├── templates/                # HTML templates
│   ├── base.html
│   ├── include/
│   │   └── navbar.html
│   └── product/
│       ├── add_product.html
│       └── all_products.html
├── static/                   # Static files
│   ├── css/
│   └── js/
│       └── ajax.js
└── README.md
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/productManagement.git
   cd productManagement
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django djangorestframework
   ```

4. **Apply migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (for admin access)
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Web Interface: http://localhost:8000
   - Admin Panel: http://localhost:8000/admin

## API Endpoints

### Products

- **GET** `/api/products/` - List all products
- **POST** `/api/products/register/` - Create a new product
- **GET** `/api/products/<id>/` - Get product details
- **PUT** `/api/products/<id>/` - Update a product
- **DELETE** `/api/products/<id>/` - Delete a product

### Request Example

**POST** `/api/products/register/`
```json
{
  "name": "Product Name",
  "price": 99.99,
  "description": "Product description here"
}
```

## Usage

### Web Interface

1. Navigate to the home page
2. View all products in the "All Products" section
3. Add new products using the "Add Product" form
4. Update or delete products as needed

### REST API

Use tools like Postman, curl, or your preferred HTTP client:

```bash
# Get all products
curl http://localhost:8000/api/products/

# Create a new product
curl -X POST http://localhost:8000/api/products/register/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Test Product","price":49.99,"description":"A test product"}'
```

## Database Models

### Product Model

```python
class Product(models.Model):
    name = CharField(max_length=100, unique=True)
    price = FloatField()
    description = TextField()
    created_at = DateTimeField(auto_now_add=True)
    uploaded_at = DateTimeField(auto_now_add=True)
```

## Contributing

1. Fork the repository
2. Create a new branch for your feature (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is open source and available under the MIT License.

## Author

Rishikesh

## Support

For issues or questions, please open an issue in the GitHub repository.
