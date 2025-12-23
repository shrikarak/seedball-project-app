# Seedball Project App

A web application to manage a seedball project. It uses Python for the backend, individual text files to store each contest entry, and the Flask framework.

## Functionalities

### User Management and Authentication
- **User Registration & Login:** The system must allow new users (e.g., project participants, administrators) to create accounts and log in securely using credentials.
- **User Roles:** The application must support distinct user roles (e.g., Admin, Project Manager, Volunteer, Guest) with varying permissions (e.g., an admin can change access rights, a volunteer can only log activities).
- **Profile Management:** Users should be able to view and update their personal information, communication preferences, and track their contributions to projects.
- **Password Recovery:** The system must provide a mechanism for users to reset forgotten passwords via email or another secure method.

### Project & Activity Tracking
- **Project Creation & Management:** Project managers must be able to create new seedball projects, define project goals (e.g., target area, species), set timelines, and assign teams.
- **Activity Logging:** Volunteers should be able to log their activities, such as:
    - Seedball Production: Recording the number of seedballs made, materials used (sand, loam, seed types), and production date.
    - Deployment: Logging where (GPS coordinates or map location), when, and how many seedballs were dispersed.
    - Monitoring: Inputting data on germination rates, plant survival, and site conditions (e.g., weather, soil type).
- **Progress Visualization:** The system must display project progress against defined goals through dashboards, charts, and maps.

### Inventory & Resource Management
- **Material Tracking:** The application must track inventory levels of raw materials (seeds, clay, compost, additives) and finished seedballs.
- **Low-Stock Alerts:** The system should automatically notify administrators when stock of a specific material falls below a predefined minimum level.
- **Resource Allocation:** Project managers must be able to allocate materials to specific projects or activities.

### Education & Information
- **Content Library:** The system must host an information/documentation library with guides, how-to videos, best practices, and information on native plant species and their requirements.
- **Search Functionality:** Users must be able to search the content library using keywords to find relevant information.

### Reporting & Data Analysis
- **Report Generation:** The system must be able to generate various reports (e.g., project impact reports, material usage reports, volunteer hour reports) in formats like PDF or Excel.
- **Data Export:** Administrators should be able to export raw data for further analysis or reporting to stakeholders/funders.
- **Data Visualization:** The application should present data insights through visual representations (e.g., maps of planting areas, graphs of survival rates).

## Deployment Guide

### Data Storage

**Note:** This application uses a file-based data storage system for simplicity. User data is stored in `data/users.json`, project information in `data/projects.json`, etc. This approach is not recommended for production environments due to potential performance and security issues. For a more robust and scalable application, consider using a database like PostgreSQL or MySQL.

### Sample Data

To populate the application with sample data, run the following command from the root of the project:

```bash
python seed.py
```

This will create sample users and projects.

### Production Deployment (Linux/macOS)

To deploy this application in a production environment (Linux/macOS), follow these steps:

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/shrikarak/seedball-project-app.git
    cd seedball-project-app
    ```

2.  **Create a virtual environment:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    pip install gunicorn
    ```

4.  **Run the application with Gunicorn:**

    ```bash
    gunicorn --bind 0.0.0.0:8000 run:app
    ```

    This will start a production-ready web server on port 8000. You can access the application at `http://<your-server-ip>:8000`.

### Production Deployment (Windows)

To deploy this application in a production environment (Windows), follow these steps:

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/shrikarak/seedball-project-app.git
    cd seedball-project-app
    ```

2.  **Create a virtual environment:**

    ```bash
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    pip install waitress
    ```

4.  **Run the application with Waitress:**

    ```bash
    waitress-serve --listen=0.0.0.0:8000 run:app
    ```

    This will start a production-ready web server on port 8000. You can access the application at `http://<your-server-ip>:8000`.
