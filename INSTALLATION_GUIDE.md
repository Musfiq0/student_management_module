# Student Management Module - Installation Guide

## Prerequisites

Before installing the Student Management module, ensure you have the following software installed on your PC:

### 1. PostgreSQL Database Server
- Download PostgreSQL from: https://www.postgresql.org/download/windows/
- Install PostgreSQL 12 or later
- During installation, remember the password you set for the `postgres` user
- Default port: 5432

### 2. Python 3.8 or Later
- Download Python from: https://www.python.org/downloads/
- During installation, check "Add Python to PATH"
- Verify installation: Open Command Prompt and run `python --version`

### 3. Odoo 18 Enterprise
- Download Odoo 18 Enterprise from: https://www.odoo.com/page/download
- Extract to a folder (e.g., `C:\Odoo18\`)

## Step-by-Step Installation

### Step 1: Install Python Dependencies
Open PowerShell as Administrator and run:
```powershell
pip install -r C:\Odoo18\server\requirements.txt
```

### Step 2: Configure PostgreSQL
1. Open pgAdmin (PostgreSQL administration tool)
2. Create a new user for Odoo:
   - Right-click on "Login/Group Roles" → "Create" → "Login/Group Role"
   - Name: `odoo`
   - Password: `odoo1234` (or your preferred password)
   - Privileges tab: Check "Can login?" and "Superuser?"
3. Create a database:
   - Right-click on "Databases" → "Create" → "Database"
   - Database name: `student`
   - Owner: `odoo`

### Step 3: Install Student Management Module
1. Copy the `student_management` folder to: `C:\Odoo18\server\custom_addons\`
2. Ensure the folder structure looks like:
   ```
   C:\Odoo18\server\custom_addons\student_management\
   ├── __init__.py
   ├── __manifest__.py
   ├── models/
   ├── views/
   ├── security/
   ├── report/
   └── data/
   ```

### Step 4: Configure Odoo
1. Navigate to `C:\Odoo18\server\`
2. Create or edit `odoo.conf` file with the following content:

```ini
[options]
addons_path = C:\Odoo18\server\odoo\addons,C:\Odoo18\server\custom_addons
admin_passwd = your_admin_password_here
db_host = localhost
db_maxconn = 64
db_name = student
db_password = odoo1234
db_port = 5432
db_user = odoo
http_port = 8069
log_level = info
```

**Important**: Replace `your_admin_password_here` with a strong password of your choice.

### Step 5: Install the Module
1. Open PowerShell and navigate to Odoo server directory:
   ```powershell
   cd "C:\Odoo18\server"
   ```

2. Install the student_management module:
   ```powershell
   python odoo-bin -c odoo.conf -d student -i student_management --stop-after-init
   ```

3. You should see output indicating successful module installation:
   ```
   Loading module student_management...
   Module student_management loaded in X.XXs
   ```

### Step 6: Start Odoo Server
```powershell
python odoo-bin -c odoo.conf
```

The server will start and you'll see:
```
HTTP service (werkzeug) running on [YourPC]:8069
```

## Accessing the Application

1. Open your web browser
2. Go to: `http://localhost:8069`
3. Login with:
   - Email: `admin`
   - Password: `admin` (default, change this for security)

## Verifying Installation

### Check if Module is Installed
1. Go to **Apps** menu in Odoo
2. Search for "Student Management"
3. It should show as "Installed"

### Access Module Features
1. Look for "Student Management" in the main menu
2. You should see:
   - **Students**: Manage student records
   - **Courses**: Manage course information
   - **Reports**: Generate student and course reports

## Troubleshooting

### Common Issues and Solutions

#### 1. Module Not Found
- **Error**: "No module named 'student_management'"
- **Solution**: Ensure the module folder is in `custom_addons` directory and `addons_path` is correctly set in `odoo.conf`

#### 2. Database Connection Error
- **Error**: "FATAL: password authentication failed for user 'odoo'"
- **Solution**: Check PostgreSQL user credentials and update `db_password` in `odoo.conf`

#### 3. Permission Denied
- **Error**: Permission errors when starting Odoo
- **Solution**: Run PowerShell as Administrator

#### 4. Port Already in Use
- **Error**: "Address already in use"
- **Solution**: Change `http_port` in `odoo.conf` to a different port (e.g., 8070)

#### 5. Module Installation Fails
- **Solution**: Try force reinstalling:
  ```powershell
  python odoo-bin -c odoo.conf -d student -i student_management --stop-after-init -u all
  ```

#### 6. Python launch.json

- **Solution**:

```{
   
    "version": "0.2.0",
    "configurations": [{
        "name": "Python: Odoo18",
        "type": "python",
        "request": "launch",
        "stopOnEntry": false,
        "python": "C:\\odoo18\\python\\python.exe", 
        "console": "integratedTerminal",
        "program": "${workspaceRoot}\\odoo-bin",
        "args": [
            "--config=${workspaceRoot}\\odoo.conf",
        ],
        "cwd": "${workspaceRoot}",
        "env": {},
        "envFile": "${workspaceRoot}/.env",
        "debugOptions": [
            "RedirectOutput"
        ]
    }]
}
```
- Add a python configuration file in odoo server folder and copy paste this code in launch.json


## Security Recommendations

1. **Change Default Password**: Update the admin password immediately after installation
2. **Database Security**: Use a strong password for the PostgreSQL `odoo` user
3. **Network Security**: If accessing from other computers, configure firewall rules appropriately
4. **Regular Backups**: Implement regular database backups

## Support

If you encounter any issues during installation:
1. Check the Odoo log files for detailed error messages
2. Ensure all prerequisites are properly installed
3. Verify file permissions in the Odoo directories
4. Contact the developer with specific error messages and system information

## System Requirements

- **OS**: Windows 10/11 (64-bit)
- **RAM**: Minimum 4GB, Recommended 8GB+
- **Storage**: At least 2GB free space
- **Network**: Internet connection for initial setup and updates