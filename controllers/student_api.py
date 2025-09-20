# -*- coding: utf-8 -*-

import json
import logging
from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class StudentManagementAPI(http.Controller):
    """
    REST API Controller for Student Management System
    Provides JSON endpoints for external integration
    """

    @http.route('/student_management/students', type='http', auth='user', 
                methods=['GET'], csrf=False)
    def get_students(self, **kwargs):
        """
        GET /student_management/students
        Returns list of all students in JSON format
        """
        try:
            students = request.env['student_management.student'].search([])
            student_data = []
            
            for student in students:
                courses = [{'id': course.id, 'name': course.name, 'code': course.code} 
                          for course in student.course_ids]
                
                student_data.append({
                    'id': student.id,
                    'name': student.name,
                    'email': student.email,
                    'roll_no': student.roll_no,
                    'department': student.department,
                    'courses': courses,
                    'course_count': student.course_count,
                    'active': student.active
                })
            
            response_data = {
                'success': True,
                'message': 'Students retrieved successfully',
                'data': student_data,
                'count': len(student_data)
            }
            
            return request.make_response(
                json.dumps(response_data, default=str),
                headers=[('Content-Type', 'application/json')]
            )
            
        except Exception as e:
            _logger.error(f"Error fetching students: {str(e)}")
            return request.make_response(
                json.dumps({
                    'success': False,
                    'message': f'Error fetching students: {str(e)}',
                    'data': None
                }),
                status=500,
                headers=[('Content-Type', 'application/json')]
            )

    @http.route('/student_management/courses', type='http', auth='user', 
                methods=['GET'], csrf=False)
    def get_courses(self, **kwargs):
        """
        GET /student_management/courses
        Returns list of all courses in JSON format
        """
        try:
            courses = request.env['student_management.course'].search([])
            course_data = []
            
            for course in courses:
                students = [{'id': student.id, 'name': student.name, 'roll_no': student.roll_no} 
                           for student in course.student_ids]
                
                course_data.append({
                    'id': course.id,
                    'name': course.name,
                    'code': course.code,
                    'credit': course.credit,
                    'description': course.description,
                    'students': students,
                    'student_count': course.student_count,
                    'active': course.active
                })
            
            response_data = {
                'success': True,
                'message': 'Courses retrieved successfully',
                'data': course_data,
                'count': len(course_data)
            }
            
            return request.make_response(
                json.dumps(response_data, default=str),
                headers=[('Content-Type', 'application/json')]
            )
            
        except Exception as e:
            _logger.error(f"Error fetching courses: {str(e)}")
            return request.make_response(
                json.dumps({
                    'success': False,
                    'message': f'Error fetching courses: {str(e)}',
                    'data': None
                }),
                status=500,
                headers=[('Content-Type', 'application/json')]
            )

    @http.route('/student_management/course/<int:course_id>/students', 
                type='http', auth='user', methods=['GET'], csrf=False)
    def get_course_students(self, course_id, **kwargs):
        """
        GET /student_management/course/<course_id>/students
        Returns students enrolled in a specific course
        """
        try:
            course = request.env['student_management.course'].browse(course_id)
            if not course.exists():
                return request.make_response(
                    json.dumps({
                        'success': False,
                        'message': 'Course not found',
                        'data': None
                    }),
                    status=404,
                    headers=[('Content-Type', 'application/json')]
                )
            
            student_data = []
            for student in course.student_ids:
                student_data.append({
                    'id': student.id,
                    'name': student.name,
                    'email': student.email,
                    'roll_no': student.roll_no,
                    'department': student.department,
                    'course_count': student.course_count
                })
            
            response_data = {
                'success': True,
                'message': f'Students for course {course.name} retrieved successfully',
                'data': {
                    'course': {
                        'id': course.id,
                        'name': course.name,
                        'code': course.code,
                        'credit': course.credit
                    },
                    'students': student_data
                },
                'count': len(student_data)
            }
            
            return request.make_response(
                json.dumps(response_data, default=str),
                headers=[('Content-Type', 'application/json')]
            )
            
        except Exception as e:
            _logger.error(f"Error fetching course students: {str(e)}")
            return request.make_response(
                json.dumps({
                    'success': False,
                    'message': f'Error fetching course students: {str(e)}',
                    'data': None
                }),
                status=500,
                headers=[('Content-Type', 'application/json')]
            )

    @http.route('/student_management/student', type='json', auth='user', 
                methods=['POST'], csrf=False)
    def create_student(self, **kwargs):
        """
        POST /student_management/student
        Creates a new student record
        """
        try:
            data = request.httprequest.get_json()
            
            # Validate required fields
            required_fields = ['name', 'email', 'roll_no', 'department']
            for field in required_fields:
                if field not in data or not data[field]:
                    return {
                        'success': False,
                        'message': f'Missing required field: {field}',
                        'data': None
                    }
            
            # Create student record
            student = request.env['student_management.student'].create({
                'name': data['name'],
                'email': data['email'],
                'roll_no': data['roll_no'],
                'department': data['department']
            })
            
            # Enroll in courses if provided
            if 'course_ids' in data and data['course_ids']:
                course_ids = data['course_ids']
                if isinstance(course_ids, list):
                    student.course_ids = [(6, 0, course_ids)]
            
            return {
                'success': True,
                'message': 'Student created successfully',
                'data': {
                    'id': student.id,
                    'name': student.name,
                    'email': student.email,
                    'roll_no': student.roll_no,
                    'department': student.department
                }
            }
            
        except Exception as e:
            _logger.error(f"Error creating student: {str(e)}")
            return {
                'success': False,
                'message': f'Error creating student: {str(e)}',
                'data': None
            }

    @http.route('/student_management/course', type='json', auth='user', 
                methods=['POST'], csrf=False)
    def create_course(self, **kwargs):
        """
        POST /student_management/course
        Creates a new course record
        """
        try:
            data = request.httprequest.get_json()
            
            # Validate required fields
            required_fields = ['name', 'code', 'credit']
            for field in required_fields:
                if field not in data or not data[field]:
                    return {
                        'success': False,
                        'message': f'Missing required field: {field}',
                        'data': None
                    }
            
            # Create course record
            course = request.env['student_management.course'].create({
                'name': data['name'],
                'code': data['code'],
                'credit': data['credit'],
                'description': data.get('description', '')
            })
            
            return {
                'success': True,
                'message': 'Course created successfully',
                'data': {
                    'id': course.id,
                    'name': course.name,
                    'code': course.code,
                    'credit': course.credit,
                    'description': course.description
                }
            }
            
        except Exception as e:
            _logger.error(f"Error creating course: {str(e)}")
            return {
                'success': False,
                'message': f'Error creating course: {str(e)}',
                'data': None
            }

    @http.route('/student_management/enroll', type='json', auth='user', 
                methods=['POST'], csrf=False)
    def enroll_student(self, **kwargs):
        """
        POST /student_management/enroll
        Enrolls a student in one or more courses
        """
        try:
            data = request.httprequest.get_json()
            
            # Validate required fields
            if 'student_id' not in data or 'course_ids' not in data:
                return {
                    'success': False,
                    'message': 'Missing required fields: student_id and course_ids',
                    'data': None
                }
            
            student_id = data['student_id']
            course_ids = data['course_ids']
            
            if not isinstance(course_ids, list):
                course_ids = [course_ids]
            
            # Get student record
            student = request.env['student_management.student'].browse(student_id)
            if not student.exists():
                return {
                    'success': False,
                    'message': 'Student not found',
                    'data': None
                }
            
            # Validate courses exist
            courses = request.env['student_management.course'].browse(course_ids)
            if len(courses) != len(course_ids):
                return {
                    'success': False,
                    'message': 'One or more courses not found',
                    'data': None
                }
            
            # Enroll student in courses
            student.course_ids = [(4, course_id) for course_id in course_ids]
            
            return {
                'success': True,
                'message': f'Student {student.name} enrolled in {len(course_ids)} courses',
                'data': {
                    'student': {
                        'id': student.id,
                        'name': student.name,
                        'roll_no': student.roll_no
                    },
                    'enrolled_courses': [{'id': c.id, 'name': c.name, 'code': c.code} 
                                       for c in courses]
                }
            }
            
        except Exception as e:
            _logger.error(f"Error enrolling student: {str(e)}")
            return {
                'success': False,
                'message': f'Error enrolling student: {str(e)}',
                'data': None
            }