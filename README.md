# Restaurant Order Management System

A web-based restaurant ordering and management system developed to help a restaurant manage online collection orders, payments, menu items and order processing.

**Live Application:** https://restaurant-order-management-kzge.onrender.com/menu/  
**GitHub Repository:** https://github.com/SindyG20/restaurant-order-management

## Project Overview

This project addresses the challenges of managing customer orders through phone calls and handwritten records.

In a traditional ordering process, restaurant staff receive orders over the phone, manually record customer details and order information, and contact customers when their food is ready. This can make order management difficult and create unnecessary delays, particularly when multiple orders are being handled.

The Restaurant Order Management System provides a centralised online platform where customers can browse the menu, place collection orders and make payments. Restaurant staff can manage incoming orders and update their progress, while the owner can manage the menu, staff and online ordering availability.

The system focuses on improving order organisation, reducing manual administration and making the collection process more efficient.

## Key Features

### Customer Features
- Browse the restaurant menu and view item descriptions, prices and images.
- Add items to a shopping cart.
- Update item quantities and remove items.
- Register and log in to an account.
- Place online collection orders.
- Choose between Paystack online payments and Pay on Collection.
- Retry unsuccessful online payments.
- View order history and track order progress.
- Receive in-app notifications about order updates.

### Staff Features
- Access a dedicated staff dashboard.
- View and manage incoming online orders.
- Update order statuses as orders progress.
- Mark Pay on Collection payments as paid.
- Manage menu item availability.
- Pause or resume online ordering.

### Owner Features
- Access an owner dashboard with order and payment statistics.
- Add, edit and manage menu items.
- Upload menu item images.
- Manage staff access.
- Monitor online ordering activity.
- Pause or resume online ordering.

## Order Management Workflow

Orders follow a structured workflow:

1. A customer browses the menu and adds items to their cart.
2. The customer logs in and proceeds to checkout.
3. The customer selects a payment method.
4. The system creates the order and its associated items.
5. If Paystack is selected, the customer completes an online payment.
6. The payment is verified by the Django backend before the order is treated as paid.
7. Staff receive the order and update its status.
8. The customer can track the order until collection.

**Payment options:**
- **Paystack:** Online payment with server-side transaction verification.
- **Pay on Collection:** The customer pays when collecting the order.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django | Backend web framework |
| HTML5 | Page structure |
| CSS3 | Styling and responsive layouts |
| JavaScript | Client-side interactions and notification polling |
| PostgreSQL | Relational database |
| Supabase | PostgreSQL hosting and image storage |
| Paystack | Online payment integration |
| Gunicorn | Production application server |
| WhiteNoise | Static file serving |
| Render | Application deployment |
| Git and GitHub | Version control and source code management |

## Application Architecture

The application uses Django's Model-View-Template architecture.

- **Models:** Define the application's data structures, including menu items, orders, payments and notifications.
- **Views:** Handle business logic, user requests, checkout, payment processing and dashboard operations.
- **Templates:** Render the customer-facing pages and staff and owner dashboards.
- **Database:** PostgreSQL stores application data.
- **Storage:** Supabase Storage stores uploaded menu item images.
- **Payment integration:** Paystack processes online payments, while Django verifies transactions server-side.

## Security and Access Control

The application includes:
- Authentication for protected customer and management pages.
- Role-based access for customers, online staff and owners.
- Server-side validation of checkout information and prices.
- Server-side Paystack transaction verification.
- Payment credentials and database configuration stored in environment variables.
- CSRF protection.
- HTTPS configuration for production.
- Secure handling of uploaded menu images through Supabase Storage.

## Local Installation and Setup

### Prerequisites

- Python
- Git
- A Supabase project with PostgreSQL and Storage configured
- Paystack test account credentials for online payment testing

### 1. Clone the repository

```bash
git clone https://github.com/SindyG20/restaurant-order-management.git
cd restaurant-order-management
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
```

On Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root and configure the following variables using your own credentials:

```env
DJANGO_SECRET_KEY=your_django_secret_key
DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
CSRF_TRUSTED_ORIGINS=

DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=your_database_host
DB_PORT=your_database_port

SUPABASE_S3_ENDPOINT=your_supabase_s3_endpoint
SUPABASE_S3_REGION=your_supabase_s3_region
SUPABASE_S3_ACCESS_KEY=your_supabase_access_key
SUPABASE_S3_SECRET_KEY=your_supabase_secret_key
SUPABASE_PUBLIC_STORAGE_DOMAIN=your_public_storage_domain

PAYSTACK_PUBLIC_KEY=your_paystack_public_key
PAYSTACK_SECRET_KEY=your_paystack_secret_key
PAYSTACK_CALLBACK_URL=http://127.0.0.1:8000/payments/verify/
```

Use your own credentials. Never commit your `.env` file or expose secret keys in the repository.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application at:

http://127.0.0.1:8000/menu/

## Deployment

The application is deployed using Render.

- **Build command:** `bash build.sh`
- **Start command:** `gunicorn config.wsgi:application`
- **Database:** Supabase PostgreSQL
- **Image storage:** Supabase Storage
- **Static files:** WhiteNoise

Production configuration and credentials are supplied through Render environment variables.

## Future Improvements

Potential improvements include:
- More comprehensive automated testing.
- Improved real-time notification functionality.
- Additional reporting and analytics.
- Further optimisation of the customer and staff experience.

## Project Status

**Status: Deployed and tested.**

The application is live and its main customer, payment, staff and owner workflows have been tested.

## Author

Developed as a software development project to explore practical problem-solving, backend development, database integration, payment processing and deployment.

**Developer:** Sindisiwe Gumede  
**GitHub:** https://github.com/SindyG20
