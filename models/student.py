# -*- coding: utf-8 -*-

import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Student(models.Model):
    _name = 'student_management.student'
    _description = 'Student Management - Student'
    _rec_name = 'name'
    _order = 'name'

    # Basic Information Fields
    name = fields.Char(
        string='Student Name',
        required=True,
        index=True,
        help='Full name of the student'
    )
    
    email = fields.Char(
        string='Email Address',
        required=True,
        index=True,
        help='Student email address for communication'
    )
    
    roll_no = fields.Char(
        string='Roll Number',
        required=True,
        index=True,
        help='Unique roll number for the student'
    )
    
    department = fields.Char(
        string='Department',
        required=True,
        index=True,
        help='Department where student is enrolled'
    )

    # Many-to-many relationship with courses
    course_ids = fields.Many2many(
        comodel_name='student_management.course',
        relation='student_course_rel',
        column1='student_id',
        column2='course_id',
        string='Enrolled Courses',
        help='Courses in which this student is enrolled'
    )

    # Computed fields for better reporting
    course_count = fields.Integer(
        string='Number of Courses',
        compute='_compute_course_count',
        store=True,
        help='Total number of courses enrolled'
    )

    active = fields.Boolean(
        string='Active',
        default=True,
        help='Set to false to hide the student without removing it'
    )

    # Computed methods
    @api.depends('course_ids')
    def _compute_course_count(self):
        """Compute the number of courses enrolled by the student"""
        for student in self:
            student.course_count = len(student.course_ids)

    # Constraint for unique roll number
    _sql_constraints = [
        ('roll_no_unique', 'unique(roll_no)', 'Roll number must be unique!'),
        ('email_unique', 'unique(email)', 'Email address must be unique!'),
    ]

    @api.constrains('email')
    def _check_email_format(self):
        """Validate email format using proper Odoo 18 validation"""
        for record in self:
            if record.email:
                # Use a more robust email validation pattern
                email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
                if not re.match(email_pattern, record.email):
                    raise ValidationError("Please enter a valid email address format (e.g., user@domain.com).")

    @api.constrains('roll_no')
    def _check_roll_no_format(self):
        """Validate roll number format"""
        for record in self:
            if record.roll_no:
                if not record.roll_no.strip():
                    raise ValidationError("Roll number cannot be empty or contain only spaces.")
                if len(record.roll_no.strip()) < 2:
                    raise ValidationError("Roll number must be at least 2 characters long.")

    @api.constrains('name')
    def _check_name_format(self):
        """Validate student name format"""
        for record in self:
            if record.name:
                if not record.name.strip():
                    raise ValidationError("Student name cannot be empty or contain only spaces.")
                if len(record.name.strip()) < 2:
                    raise ValidationError("Student name must be at least 2 characters long.")
    
    # Action methods for buttons
    def action_show_enrolled_courses(self):
        """Action to show enrolled courses in a popup"""
        return {
            'name': 'Enrolled Courses',
            'type': 'ir.actions.act_window',
            'res_model': 'student_management.course',
            'view_mode': 'list,form',
            'domain': [('id', 'in', self.course_ids.ids)],
            'target': 'new',
            'context': {'default_student_id': self.id}
        }