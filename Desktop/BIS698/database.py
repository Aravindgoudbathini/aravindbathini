import mysql.connector

# Database Configuration
DB_CONFIG = {
    "host": "localhost",
    "port": 3306,
    "user": "root",  # Change if needed
    "password": "Aravind@0074",  # Change if needed
    "database": "ims_db"
}

# Function to connect to MySQL
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

# Function to create the database and tables
def create_database():
    conn = mysql.connector.connect(
        host=DB_CONFIG["host"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"]
    )
    cursor = conn.cursor()
    
    cursor.execute("CREATE DATABASE IF NOT EXISTS ims_db")
    cursor.close()
    conn.close()

    # Connect to the newly created database
    conn = get_db_connection()
    cursor = conn.cursor()

    # 🚀 **Force Drop Old Tables (Fix Unknown Column Error)**
    cursor.execute("DROP TABLE IF EXISTS orders, products, users;")

    # ✅ Create Users Table (UserID Manually Assigned)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        userid VARCHAR(50) PRIMARY KEY,  -- ✅ Manually assigned User ID
        name VARCHAR(100) NOT NULL,
        username VARCHAR(50) UNIQUE NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        phone_number VARCHAR(20) NOT NULL,
        password VARCHAR(255) NOT NULL,  -- 🔒 Store hashed passwords
        role ENUM('admin', 'customer') NOT NULL DEFAULT 'customer'
    )""")

    # ✅ Create Inventory Table (ProductID Auto Increment)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        productid INT AUTO_INCREMENT PRIMARY KEY,  -- ✅ Auto Increment Product ID
        name VARCHAR(100) NOT NULL,
        description TEXT NOT NULL,
        price DECIMAL(10,2) NOT NULL,
        stock INT NOT NULL,
        image VARCHAR(255) NOT NULL  -- ✅ Stores image file path
    )""")

    # ✅ Create Orders Table (OrderID Auto Increment)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        orderid INT AUTO_INCREMENT PRIMARY KEY,  -- ✅ Auto Increment Order ID
        userid VARCHAR(50) NOT NULL,
        items TEXT NOT NULL,
        total_price DECIMAL(10,2) NOT NULL,
        status ENUM('pending', 'shipped', 'delivered') DEFAULT 'pending',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,  -- ✅ Auto store order date
        FOREIGN KEY (userid) REFERENCES users(userid) ON DELETE CASCADE ON UPDATE CASCADE
    )""")

    # ✅ Insert Default Users (Prevent Duplicate Entries)
    default_users = [
        ("U1001", "Admin User", "admin", "admin@ims.com", "9876543210", "admin123", "admin"),
        ("U1002", "John Doe", "john_doe", "john@example.com", "9234567890", "customer123", "customer"),
        ("U1003", "Jane Smith", "jane_smith", "jane@example.com", "9123456789", "customer456", "customer"),
    ]

    try:
        cursor.executemany(
            "INSERT INTO users (userid, name, username, email, phone_number, password, role) VALUES (%s, %s, %s, %s, %s, %s, %s)",
            default_users
        )
    except mysql.connector.IntegrityError:
        print("⚠️ Default users already exist.")

    # ✅ Insert Sample Products with Images (Prevent Duplicate Entries)
    sample_products = [
        ("Laptop", "High-performance laptop.", 899.99, 10, "images/laptop.jpg"),
        ("Smartphone", "Latest model smartphone.", 599.99, 20, "images/phone.jpeg"),
        ("Headphones", "Wireless noise-canceling headphones.", 199.99, 15, "images/headphones.png"),
        ("Smartwatch", "Fitness tracking smartwatch.", 149.99, 12, "images/smartwatch.png"),
        ("Camera", "Professional DSLR camera.", 749.99, 8, "images/camera.jpeg"),
    ]

    try:
        cursor.executemany(
            "INSERT INTO products (name, description, price, stock, image) VALUES (%s, %s, %s, %s, %s)", 
            sample_products
        )
    except mysql.connector.IntegrityError:
        print("⚠️ Default products already exist.")

    # ✅ Insert Sample Orders (Prevent Duplicate Entries)
    sample_orders = [
        ("U1002", "Laptop, Headphones", 1099.98, "pending"),
        ("U1003", "Smartphone, Smartwatch", 748.99, "shipped"),
    ]

    try:
        cursor.executemany(
            "INSERT INTO orders (userid, items, total_price, status) VALUES (%s, %s, %s, %s)",
            sample_orders
        )
    except mysql.connector.IntegrityError:
        print("⚠️ Default orders already exist.")

    conn.commit()
    conn.close()
    print("✅ Database setup completed successfully!")

# Run Database Setup
if __name__ == "__main__":
    create_database()
