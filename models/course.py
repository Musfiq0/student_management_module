# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Course(models.Model):
    _name = 'student_management.course'
    _description = 'Student Management - Course'
    _rec_name = 'name'
    _order = 'name'

    # Basic Course Information
    name = fields.Char(
        string='Course Name',
        required=True,
        index=True,
        help='Name of the course'
    )
    
    code = fields.Char(
        string='Course Code',
        required=True,
        index=True,
        help='Unique code for the course'
    )
    
    credit = fields.Integer(
        string='Credits',
        required=True,
        default=1,
        help='Number of credits for this course'
    )

    # Additional course information
    description = fields.Text(
        string='Course Description',
        help='Detailed description of the course'
    )

    # Many-to-many relationship with students
    student_ids = fields.Many2many(
        comodel_name='student_management.student',
        relation='student_course_rel',
        column1='course_id',
        column2='student_id',
        string='Enrolled Students',
        help='Students enrolled in this course'
    )

    student_count = fields.Integer(compute='_compute_student_count', string='Student Count', store=True)

    active = fields.Boolean(
        string='Active',
        default=True,
        help='Set to false to hide the course without removing it'
    )

    # Computed methods
    @api.depends('student_ids')
    def _compute_student_count(self):
        """Compute the number of students enrolled in the course"""
        for course in self:
            course.student_count = len(course.student_ids)

    # Constraint for unique course code
    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Course code must be unique!'),
        ('credit_positive', 'check(credit > 0)', 'Credits must be a positive number!'),
    ]

    @api.constrains('code')
    def _check_code_format(self):
        """Validate course code format"""
        for record in self:
            if record.code:
                if not record.code.strip():
                    raise ValidationError("Course code cannot be empty or contain only spaces.")
                if len(record.code.strip()) < 2:
                    raise ValidationError("Course code must be at least 2 characters long.")
    
    @api.constrains('name')
    def _check_name_length(self):
        """Validate course name length"""
        for record in self:
            if record.name:
                if not record.name.strip():
                    raise ValidationError("Course name cannot be empty or contain only spaces.")
                if len(record.name.strip()) < 3:
                    raise ValidationError("Course name must be at least 3 characters long.")

    @api.constrains('credit')
    def _check_credit_value(self):
        """Validate credit value is within reasonable range"""
        for record in self:
            if record.credit:
                if record.credit < 1:
                    raise ValidationError("Course credits must be at least 1.")
                if record.credit > 10:
                    raise ValidationError("Course credits cannot exceed 10.")

    # Action methods
    def action_show_enrolled_students(self):
        """Action to show enrolled students in a popup"""
        return {
            'name': 'Enrolled Students',
            'type': 'ir.actions.act_window',
            'res_model': 'student_management.student',
            'view_mode': 'list,form',
            'domain': [('id', 'in', self.student_ids.ids)],
            'target': 'new',
            'context': {'default_course_id': self.id}
        }