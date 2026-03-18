# Hospital Management System

A modern, responsive web application for managing hospital patient records built with Flask and SQLite.

## Features

- ✅ **Add New Patients** - Register patients with name, age, and medical problems
- ✅ **View Patient List** - Display all patients in a clean, organized table
- ✅ **Edit Patient Information** - Update patient details and status
- ✅ **Delete Patients** - Remove patient records with confirmation
- ✅ **Search Patients** - Find patients by name or medical problem
- ✅ **Patient Status Management** - Track patient status (Active, Discharged, Under Treatment)
- ✅ **Responsive Design** - Works on desktop, tablet, and mobile devices
- ✅ **Modern UI** - Beautiful Bootstrap-based interface with icons
- ✅ **Error Handling** - Proper validation and error messages
- ✅ **Flash Messages** - User-friendly success/error notifications

## Screenshots

The application features a clean, modern interface with:
- Navigation bar with hospital branding
- Add patient form with validation
- Patient records table with action buttons
- Search functionality
- Edit patient forms
- Responsive design for all devices

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

4. **Open your browser and go to:**
   ```
   http://localhost:5000
   ```

## Deploy (Render)

1. Push this folder to a Git repository (GitHub).
2. Ensure these files exist: `Procfile`, `render.yaml`, `requirements.txt`, `runtime.txt`.
3. On Render, create a New Web Service and connect your repo.
4. Render auto-detects settings from `render.yaml`. Deploy.
5. Once live, use the Render URL to access the app.

Notes:
- App uses SQLite (`patients.db`). For multiple instances or persistence, attach a disk or migrate to a managed DB.

## Deploy (Railway)

1. Push to GitHub.
2. Create a new Railway project from the repo.
3. Set Start Command to:
   ```
   gunicorn main:app --timeout 120 --workers 3 --threads 2 --preload
   ```
4. Set `PYTHON_VERSION=3.11.8` environment variable if needed.
5. Deploy and open the provided URL.

## Usage

### Adding a Patient
1. Fill in the patient's name, age, and medical problem
2. Click "Add Patient" button
3. The patient will appear in the list below

### Managing Patients
- **Edit**: Click the edit (pencil) icon to modify patient information
- **Delete**: Click the delete (trash) icon to remove a patient
- **Search**: Use the search bar to find specific patients

### Patient Status
- **Active**: Currently admitted patients
- **Discharged**: Patients who have been released
- **Under Treatment**: Patients receiving ongoing treatment

## File Structure

```
HospitalApp/
├── main.py              # Main Flask application
├── init_db.py           # Database initialization script
├── requirements.txt     # Python dependencies
├── patients.db          # SQLite database (auto-created)
├── README.md           # This file
└── templates/
    ├── index.html      # Main page with patient list and add form
    ├── edit.html       # Edit patient form
    └── search.html     # Search functionality page
```

## Database Schema

The application uses SQLite with the following table structure:

```sql
CREATE TABLE patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    problem TEXT NOT NULL,
    admission_date TEXT,
    status TEXT DEFAULT 'Active'
);
```

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Database**: SQLite (lightweight, file-based database)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Icons**: Font Awesome
- **JavaScript**: Bootstrap JavaScript components

## Customization

### Adding New Features
- Modify `main.py` to add new routes and functionality
- Update templates in the `templates/` folder
- Add new database fields in the `init_db()` function

### Styling
- Edit the CSS in the `<style>` sections of HTML files
- Replace Bootstrap classes for different styling
- Add custom CSS files for more complex styling

### Database Changes
- Update the `init_db()` function in `main.py`
- Run the application to apply database changes
- Consider backing up existing data before major changes

## Troubleshooting

### Common Issues

1. **Port already in use:**
   - Change the port in `main.py`: `app.run(debug=True, port=5001)`

2. **Database errors:**
   - Delete `patients.db` and restart the application
   - Check file permissions in the project directory

3. **Import errors:**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version (3.7+ recommended)

4. **Template errors:**
   - Verify all template files are in the `templates/` folder
   - Check for syntax errors in HTML files

## Security Notes

- This is a basic application for demonstration purposes
- For production use, consider:
  - Adding user authentication
  - Implementing proper input validation
  - Using environment variables for sensitive data
  - Adding HTTPS encryption
  - Implementing proper session management

## License

This project is open source and available under the MIT License.

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the code comments for guidance
3. Ensure all dependencies are properly installed 