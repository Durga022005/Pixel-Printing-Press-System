# Pixel Printing Press Management System

## Abstract :

The Pixel **Printing Press Management System** is a web-based application developed using **Python (Flask), MySQL, HTML, CSS, and JavaScript**. The main objective of this system is to simplify the printing order process and efficiently manage printing services in a printing press.
This system allows users to register and log in, browse different design categories such as **posters, banners, and business cards**, select their preferred design, enter the required quantity, and place orders online. All booking details are stored in the database, making order management and tracking easier.
The administrator can log in to the admin panel to manage customer orders, update order status, and monitor printing activities. This reduces manual work, improves accuracy, and saves time.
Overall, the system provides a simple, fast, and organized solution for managing printing services and customer orders effectively.

## Technologies Used :

* Python (Flask)
* MySQL
* HTML
* CSS
* JavaScript

## Program Implementation :

The Pixel Printing Press Management System includes the following modules:

* User Module – Registration, login, browsing designs, placing orders
* Booking Module – Order booking and storing details
* Billing Module – Managing order quantity and billing
* Admin Module – Managing customer orders, uploading designs, updating order status

The system stores all data in the MySQL database and provides a simple and user-friendly interface.

## Project Structure :

### Main File :

* `app.py`

### Admin Pages :

* `admin_layout.html`
* `admin_login.html`
* `admin_orders.html`
* `admin_upload.html`

### User Pages :

* `book.html`
* `category_design.html`
* `place_order.html`
* `profile.html`
* `user_dashboard.html`
* `user_designs.html`
* `user_login.html`
* `user_orders.html`
* `user_register.html`
* `home.html`
* `layout.html`
* `track_order.html`
* `user_layout.html`

### CSS Files :

* `adminstyle.css`
* `style.css`

### JavaScript :

* `main.js`

## Screen Layout / Run Project :

Run the project using:

```bash
py app.py
```
Then open in browser:

```bash
http://127.0.0.1:5000
```
## Features :

* User registration and login
* Browse poster/banner/business card designs
* Place printing orders online
* Track order details
* Admin order management
* Upload and manage designs
* Database storage for customer orders

## Conclusion :

The Pixel Printing Press Management System simplifies the process of managing printing services and customer orders.
Users can easily browse available designs, select posters, banners, or business cards, and place orders without visiting the shop directly.
The system provides separate modules for **Admin** and **User**, making the application efficient and user-friendly.

## Overall, the system :

* Reduces manual work
* Saves time
* Improves order tracking
* Enhances customer convenience

## Future Enhancements :

The system can be improved further by adding:

* Online payment integration
* Live order tracking notifications
* SMS/Email notifications for order updates
* Mobile application support (Android/iOS)
* AI-based design recommendation system
* Custom design upload option for users
