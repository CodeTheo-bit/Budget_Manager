# Personal Budget & Expense Manager

## Overview

This is a simple, intuitive desktop application designed to help users track their income and expenses, categorize transactions, and manage their personal finances effectively. Built with Python's Tkinter for the graphical user interface and SQLite for local data storage, it provides a straightforward way to monitor spending habits and income streams.

## Features

* **Add Transactions:** Easily record income and expense entries.
* **Categorization:** Assign categories (e.g., Food, Travel, Rent, Shopping, Others) to each transaction for better organization.
* **Notes:** Add optional notes to transactions for additional details.
* **Date & Time Stamping:** Automatically records the date and time of each transaction.
* **Transaction History:** View all past transactions in a clear, sortable table.
* **Persistent Storage:** All data is saved locally using an SQLite database, ensuring your financial records are secure and accessible even after closing the application.

## Technologies Used

* **Python 3.x:** The core programming language.
* **Tkinter:** Python's standard GUI (Graphical User Interface) toolkit for creating the desktop application.
* **SQLite3:** A lightweight, file-based relational database management system used for storing all transaction data.
* **`datetime` module:** For handling and formatting transaction timestamps.

## Screenshots

*(Optional: Replace these placeholders with actual screenshots of your application running)*

![Screenshot 1: Main Application Window](https://via.placeholder.com/800x450?text=Screenshot+of+Main+Window)
*A view of the main application window showing input fields and the transaction history table.*

## How to Run

Follow these steps to set up and run the application on your local machine.

### Prerequisites

* Python 3.x installed on your system. (Most modern operating systems come with Python pre-installed or make it easy to install).

### Installation & Setup

1.  **Clone the Repository:**
    Open your Git Bash (or command prompt/terminal) and clone this repository to your local machine:
    ```bash
    git clone [https://github.com/YOUR_USERNAME/personal-budget-manager.git](https://github.com/YOUR_USERNAME/personal-budget-manager.git)
    ```
    *Replace `YOUR_USERNAME` with your actual GitHub username.*

2.  **Navigate to the Project Directory:**
    Change your current directory to the cloned project folder:
    ```bash
    cd personal-budget-manager
    ```

3.  **Run the Application:**
    Execute the main Python script:
    ```bash
    python app.py
    ```

The application window should now open, ready for you to start managing your budget!

## Database File

The application uses an SQLite database named `expenses.db`, which will be created automatically in the project directory if it doesn't already exist. All your transaction data will be stored in this file.

## Future Enhancements (Planned Features)

* **Data Visualization:** Integrate Matplotlib to display financial trends, such as:
    * Pie charts for expense categories.
    * Line graphs for income vs. expense over time.
* **Filtering and Searching:** Add options to filter transactions by date range, category, or search by note.
* **Export Data:** Implement functionality to export transaction data to CSV or other formats.
* **Balance Summary:** Display current balance and summaries of total income/expenses.
* **User Authentication:** (For a multi-user version) Implement basic user login.

## Contributing

Contributions are welcome! If you have suggestions for improvements or new features, please open an issue or submit a pull request.

## License

*(Optional: If you plan to add a license, specify it here. Otherwise, you can remove this section.)*
This project is open-source. (e.g., "This project is licensed under the MIT License - see the LICENSE.md file for details.")

---# Budget_Manager
