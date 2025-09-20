# -*- coding: utf-8 -*-
{
    'name': 'Student Management',
    'version': '18.0.1.0.0',
    'summary': 'Student Management System with PostgreSQL',
    'description': """
        Complete Student Management System for Odoo 18
        ================================================
        
        Features:
        * Student and Course management
        * Many-to-many enrollment relationships
        * PostgreSQL database integration via ORM
        * Reports and advanced views
        * Security and access controls
        * Compatible with Odoo 18 features and enhanced performance
    """,
    'author': 'Musfiq',
    'website': 'https://www.studentmanagement.com',
    'category': 'Education',
    'depends': ['base', 'web'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
        'views/course_views.xml',
        'report/course_student_report.xml',
        'views/menu_views.xml',
    ],
    'demo': [
        # CSV demo data files - Import manually via Odoo interface
        # 'data/demo_courses.csv',
        # 'data/demo_students.csv', 
        # See data/CSV_IMPORT_GUIDE.md for import instructions
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
    'license': 'LGPL-3',
}