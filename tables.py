from db import get_connection

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # ----- Users -----
    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Users')
    CREATE TABLE Users (
        UserID INT IDENTITY PRIMARY KEY,
        Username VARCHAR(50),
        Password VARCHAR(50)
    );
    """)

    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM Users WHERE Username='admin')
    INSERT INTO Users (Username, Password)
    VALUES ('admin', '12345');
    """)

    # ----- Rooms -----
    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Rooms')
    CREATE TABLE Rooms (
        RoomID INT IDENTITY PRIMARY KEY,
        RoomNumber VARCHAR(20),
        RoomType VARCHAR(50),
        Price INT,
        Status VARCHAR(20)
    );
    """)

    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM Rooms)
    INSERT INTO Rooms(RoomNumber, RoomType, Price, Status)
    VALUES 
    ('101', 'Single', 2000, 'Available'),
    ('102', 'Double', 3500, 'Available'),
    ('201', 'Deluxe', 5000, 'Available');
    """)

    # ----- Customer -----
    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Customer')
    CREATE TABLE Customer (
        CustomerID INT IDENTITY PRIMARY KEY,
        Name VARCHAR(50),
        FatherName VARCHAR(50),
        Gender VARCHAR(10),
        Phone VARCHAR(20),
        DOB DATE,
        Address VARCHAR(200),
        Nationality VARCHAR(50)
    );
    """)

    # ----- Booking -----
    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Booking')
    CREATE TABLE Booking (
        BookingID INT IDENTITY PRIMARY KEY,
        CustomerID INT,
        RoomID INT,
        CheckIn DATE,
        CheckOut DATE,
        TotalAmount INT,
        FOREIGN KEY(CustomerID) REFERENCES Customer(CustomerID),
        FOREIGN KEY(RoomID) REFERENCES Rooms(RoomID)
    );
    """)

    conn.commit()
    conn.close()
    print("All tables created successfully!")

if __name__ == "__main__":
    create_tables()
