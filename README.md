# Student Management Module for Odoo 18

[![Odoo Version](https://img.shields.io/badge/Odoo-18.0-blue.svg)](https://github.com/odoo/odoo/tree/18.0)
[![License](https://img.shields.io/badge/License-LGPL--3.0-green.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-yellow.svg)](https://www.python.org/)

A comprehensive Student Management System module for Odoo 18 with PostgreSQL database integration.

## 📚 Documentation

| Document | Description |
|----------|-------------|
| **[📋 INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md)** | **Step-by-step installation instructions** |

## Package Structure

```
student_management/
├── __init__.py                 # Module initialization
├── __manifest__.py            # Module definition and metadata
├── INSTALLATION_GUIDE.md      # Complete installation instructions
├── USER_GUIDE.md             # User manual and data entry guide
├── QUICK_START.md            # Quick reference and troubleshooting
├── README.md                 # This file
├── models/                   # Data models
│   ├── __init__.py
│   ├── student.py           # Student model definition
│   └── course.py            # Course model definition
├── views/                   # User interface definitions
│   ├── student_views.xml    # Student forms and lists
│   ├── course_views.xml     # Course forms and lists
│   └── menu_views.xml       # Menu structure
├── security/                # Access control
│   └── ir.model.access.csv  # User permissions
├── report/                  # Report templates
│   └── course_student_report.xml
└── data/                    # Demo/initial data (optional)
```

## Quick Setup Summary

**⚠️ Important: Follow the [INSTALLATION_GUIDE.md](INSTALLATION_GUIDE.md) for complete instructions.**

1. **Prerequisites**: Install PostgreSQL, Python 3.8+, Odoo 18
2. **Installation**: Copy this folder to Odoo's `custom_addons` directory
3. **Configuration**: Update `odoo.conf` with database settings
4. **Module Installation**: Run installation command
5. **Access**: Login to Odoo and use the Student Management module

## Next Steps
1. Install the module via the Odoo Apps interface
2. Create your first student and course records
3. Test the enrollment functionality
4. Access data directly via PostgreSQL database queries

All data is stored in PostgreSQL and can be accessed directly through standard SQL queries or through Odoo's ORM interface.

## 📋 Requirements

- **Odoo**: 18.0+
- **Python**: 3.8+
- **PostgreSQL**: 13+
- **OS**: Windows 10/11, Linux, macOS

## Problems Faced

1. Was facing problem with student and course views using tree, switched to list instead.

2. course reports were not storing in the database, had to redo the api calls for storing and remove grouping of course and students in the XML view of report.

3. I had to use AI and youtube for the most part since I haven't used Odoo before but was able to successfully implement all the logics and requirements. 
